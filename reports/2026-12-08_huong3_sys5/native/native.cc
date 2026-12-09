#include <chrono>
#include <functional>
#include <functional>
#include <numeric>
#include "controller.h"
#include "ns3/applications-module.h"
#include "ns3/core-module.h"
#include "ns3/internet-module.h"
#include "ns3/lte-module.h"
#include "ns3/lte-enb-component-carrier-manager.h"
#include "ns3/component-carrier-enb.h"
#include "ns3/ff-mac-sched-sap.h"
#include "ns3/ff-mac-scheduler.h"
#include "ns3/lte-pdcp-header.h"
#include "ns3/lte-radio-bearer-info.h"
#include "ns3/lte-rlc-header.h"
#include "ns3/lte-rlc-um.h"
#include "ns3/mobility-module.h"
#include "ns3/network-module.h"
#include "ns3/point-to-point-module.h"

#include "radio_sap.h"
#include "admission.h"

#include <algorithm>
#include <fstream>
#include <dlfcn.h>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <limits>
#include <vector>
#include <string>

using namespace ns3;

namespace
{
constexpr unsigned startSlot = 320;
unsigned gateBytes = 0;
unsigned activeSite = 0;
bool radioOpened = false;
std::map<uint32_t, unsigned> txBacklog;
unsigned txBacklogBytes = 0;
std::map<unsigned, unsigned> grantBytes;
std::map<uint32_t, Time> sourcePackets;
std::set<uint32_t> reassembled;
std::set<uint32_t> oldIngress;
Time lastOldData;
bool signalSeen = false;
std::function<void()> checkReadiness;


unsigned backoff = 0;
unsigned activateDelay = 0;
bool capacityGuard = true;
constexpr unsigned arrivalSlots = 48;
constexpr unsigned udpBytes = 500;
constexpr unsigned targetPort = 9000;
constexpr unsigned crossPort = 9001;
uint32_t targetSeq = 0;
uint32_t competingSeq = 0;
Ptr<LteUeNetDevice> targetDevice;
Ptr<LteUeNetDevice> competingDevice;
std::map<uint32_t, PendingSdu> pendingAtTx;
std::map<uint32_t, int> senderDeadlines;
std::array<unsigned, 48> plannedArrivals{};
std::array<unsigned, 48> plannedHorizons{};
std::array<unsigned, 48> plannedDeclines{};
std::string admissionPolicy = "none";


void
Write(const char* type, uint32_t seq, unsigned site, unsigned rnti, unsigned bytes)
{
    std::cout << type << ',' << Simulator::Now().GetNanoSeconds() << ',' << seq << ',' << site
              << ',' << rnti << ',' << bytes << '\n';
}

class AuditPacketId : public Tag
{
  public:
    static TypeId GetTypeId()
    {
        static TypeId tid = TypeId("ns3::AuditPacketId").SetParent<Tag>().AddConstructor<AuditPacketId>();
        return tid;
    }
    TypeId GetInstanceTypeId() const override { return GetTypeId(); }
    uint32_t GetSerializedSize() const override { return 4; }
    void Serialize(TagBuffer buffer) const override { buffer.WriteU32(id); }
    void Deserialize(TagBuffer buffer) override { id = buffer.ReadU32(); }
    void Print(std::ostream& os) const override { os << id; }
    uint32_t id = 0;
};

uint32_t
ReadSequence(Ptr<Packet> packet)
{
    auto copy = packet->Copy();
    LtePdcpHeader pdcp;
    Ipv4Header ip;
    UdpHeader udp;
    SeqTsHeader sequence;
    copy->RemoveHeader(pdcp);
    copy->RemoveHeader(ip);
    copy->RemoveHeader(udp);
    NS_ABORT_MSG_UNLESS(ip.GetProtocol() == 17 && udp.GetDestinationPort() == targetPort &&
                           copy->GetSize() == udpBytes,
                       "Unexpected target bearer SDU");
    copy->RemoveHeader(sequence);
    return sequence.GetSeq();
}

class IngressTap : public LteRlcSapProvider
{
  public:
    LteRlcSapProvider* next = nullptr;
    void TransmitPdcpPdu(TransmitPdcpPduParameters params) override
    {
        AuditPacketId id;
        id.id = ReadSequence(params.pdcpPdu);
        params.pdcpPdu->AddByteTag(id);
        if ((admissionPolicy != "none" || gateBytes != 0) && Simulator::Now() < MilliSeconds(320))
        {
            const int deadline = senderDeadlines.at(id.id);
            pendingAtTx.emplace(id.id, PendingSdu{deadline, params.pdcpPdu->GetSize()});
        }
        if (sourcePackets.contains(id.id))
        {
            oldIngress.insert(id.id);
        }
        const auto added = params.pdcpPdu->GetSize();
        NS_ABORT_MSG_UNLESS(txBacklog.emplace(id.id, added).second, "Duplicate ingress");
        txBacklogBytes += added;
        Write("ing", id.id, params.lcid, params.rnti, added);
        next->TransmitPdcpPdu(params);
    }
};

class MacTap : public LteMacSapProvider
{
  public:
    LteMacSapProvider* next = nullptr;
    void TransmitPdu(TransmitPduParameters params) override
    {
        LteRlcHeader header;
        const auto overhead = params.pdu->PeekHeader(header);
        auto tags = params.pdu->GetByteTagIterator();
        std::vector<std::pair<uint32_t, uint32_t>> intervals;
        while (tags.HasNext())
        {
            auto entry = tags.Next();
            if (entry.GetTypeId() != AuditPacketId::GetTypeId())
            {
                continue;
            }
            AuditPacketId id;
            entry.GetTag(id);
            if ((admissionPolicy != "none" || gateBytes != 0) && Simulator::Now() <= MilliSeconds(320))
            {
                auto pending = pendingAtTx.find(id.id);
                NS_ABORT_MSG_UNLESS(pending != pendingAtTx.end(), "Missing old SDU snapshot");
                const auto bytes = entry.GetEnd() - entry.GetStart();
                NS_ABORT_MSG_UNLESS(bytes <= pending->second.bytes, "Old SDU byte underflow");
                pending->second.bytes -= bytes;
                if (pending->second.bytes == 0)
                {
                    pendingAtTx.erase(pending);
                }
            }
            const auto transmitted = entry.GetEnd() - entry.GetStart();
            auto it = txBacklog.find(id.id);
            NS_ABORT_MSG_UNLESS(it != txBacklog.end() && transmitted <= it->second,
                                "Queue byte conservation failure");
            it->second -= transmitted;
            txBacklogBytes -= transmitted;
            if (sourcePackets.contains(id.id))
            {
                lastOldData = Simulator::Now();
            }
            if (!it->second)
            {
                txBacklog.erase(it);
            }
            intervals.emplace_back(entry.GetStart(), entry.GetEnd());
            Write("piece", id.id, params.lcid, params.rnti, entry.GetEnd() - entry.GetStart());
        }
        std::sort(intervals.begin(), intervals.end());
        auto position = overhead;
        for (auto [start, end] : intervals)
        {
            NS_ABORT_MSG_UNLESS(start == position && start < end, "RLC ByteTag coverage mismatch");
            position = end;
        }
        NS_ABORT_MSG_UNLESS(position == params.pdu->GetSize(), "RLC payload contains untagged bytes");
        Write("pdu", header.GetSequenceNumber().GetValue(), params.lcid, params.rnti, params.pdu->GetSize());
        Write("overhead", header.GetSequenceNumber().GetValue(), params.lcid, params.rnti, overhead);
        next->TransmitPdu(params);
    }
    void ReportBufferStatus(ReportBufferStatusParameters params) override
    {
        Write("bsr", params.txQueueHolDelay, params.lcid, params.rnti, params.txQueueSize);
        next->ReportBufferStatus(params);
    }
};

class ReassemblyTap : public LteRlcSapUser
{
  public:
    LteRlcSapUser* next = nullptr;
    void ReceivePdcpPdu(Ptr<Packet> pdcpPdu) override
    {
        reassembled.insert(ReadSequence(pdcpPdu));
        if (checkReadiness) { checkReadiness(); }
        Write("reassemble", ReadSequence(pdcpPdu), 0, targetDevice->GetRrc()->GetRnti(),
              pdcpPdu->GetSize());
        next->ReceivePdcpPdu(pdcpPdu);
    }
};

IngressTap ingress;
MacTap mac;
ReassemblyTap reassembly;

void
Drop(Ptr<const Packet> packet)
{
    AuditPacketId id;
    NS_ABORT_MSG_UNLESS(packet->FindFirstMatchingByteTag(id), "Unidentified RLC drop");
    pendingAtTx.erase(id.id);
    const auto it = txBacklog.find(id.id);
    NS_ABORT_MSG_UNLESS(it != txBacklog.end(), "Drop without ingress");
    txBacklogBytes -= it->second;
    txBacklog.erase(it);
    Write("drop", id.id, 0, targetDevice->GetRrc()->GetRnti(), packet->GetSize());
}

Ptr<LteDataRadioBearerInfo>
OnlyBearer(Ptr<Object> rrc)
{
    ObjectMapValue bearers;
    rrc->GetAttribute("DataRadioBearerMap", bearers);
    NS_ABORT_MSG_UNLESS(bearers.GetN() == 1, "Audit requires one target data bearer");
    auto bearer = DynamicCast<LteDataRadioBearerInfo>(bearers.Begin()->second);
    NS_ABORT_MSG_UNLESS(bearer && DynamicCast<LteRlcUm>(bearer->m_rlc) && bearer->m_pdcp,
                       "Audit requires one UM data bearer with PDCP");
    return bearer;
}

void
ConnectTaps(Ptr<LteEnbNetDevice> base)
{
    const auto rnti = targetDevice->GetRrc()->GetRnti();
    auto tx = OnlyBearer(base->GetRrc()->GetUeManager(rnti));
    auto rx = OnlyBearer(targetDevice->GetRrc());
    ingress.next = tx->m_rlc->GetLteRlcSapProvider();
    mac.next = base->GetComponentCarrierManager()->GetLteMacSapProvider();
    reassembly.next = rx->m_pdcp->GetLteRlcSapUser();
    tx->m_pdcp->SetLteRlcSapProvider(&ingress);
    tx->m_rlc->SetLteMacSapProvider(&mac);
    rx->m_rlc->SetLteRlcSapUser(&reassembly);
    NS_ABORT_MSG_UNLESS(tx->m_rlc->TraceConnectWithoutContext("TxDrop", MakeCallback(&Drop)),
                       "Missing UM TxDrop trace");
}

void
Receive(Ptr<Socket> socket)
{
    while (auto packet = socket->Recv())
    {
        SeqTsHeader header;
        packet->RemoveHeader(header);
        Write("rx", header.GetSeq(), 0, targetDevice->GetRrc()->GetRnti(), udpBytes);
    }
}

void
ReceiveCompeting(Ptr<Socket> socket)
{
    while (auto packet = socket->Recv())
    {
        SeqTsHeader header;
        packet->RemoveHeader(header);
        Write("bg_rx", header.GetSeq(), 1, competingDevice->GetRrc()->GetRnti(), udpBytes);
    }
}

class ResourceTap : public FfMacSchedSapUser
{
  public:
    FfMacSchedSapUser* next = nullptr;
    uint32_t cellIndex = 0, bandwidth = 0;
    bool shared = false;
    void SchedDlConfigInd(const SchedDlConfigIndParameters& params) override
    {
        const uint32_t groupSize = bandwidth == 25 ? 2 : 3;
        const auto now = Simulator::Now().GetMilliSeconds();
        uint32_t occupied = 0;
        for (const auto& build : params.m_buildDataList)
        {
            const auto& dci = build.m_dci;
            for (unsigned i = 0; i < dci.m_ndi.size(); ++i)
            {
                if (dci.m_tbsSize[i] == 0)
                {
                    continue;
                }
                NS_ABORT_MSG_UNLESS(i == 0, "Expected SISO, cannot double-count a bitmap");
                const uint32_t mask = dci.m_rbBitmap;
                NS_ABORT_MSG_UNLESS((mask & occupied) == 0, "Overlapping downlink DCI allocation");
                occupied |= mask;
                if (now < 220)
                {
                    continue;
                }
                const auto role = shared ? (dci.m_rnti == targetDevice->GetRrc()->GetRnti() ? 0U :
                                  dci.m_rnti == competingDevice->GetRrc()->GetRnti() ? 1U : 2U) : cellIndex;
                unsigned assigned = 0;
                for (unsigned group = 0; group * groupSize < bandwidth; ++group)
                {
                    if ((mask >> group) & 1U)
                    {
                        assigned += std::min(groupSize, bandwidth - group * groupSize);
                    }
                }
                NS_ABORT_MSG_UNLESS(mask >> ((bandwidth + groupSize - 1) / groupSize) == 0,
                                    "Resource bitmap extends past configured bandwidth");
                Write(dci.m_ndi[i] == 1 ? "prb_new" : "prb_retx", cellIndex, role, dci.m_rnti, assigned);
                if (role == 0 && dci.m_ndi[i] == 1)
                {
                    grantBytes[now] = dci.m_tbsSize[i];
                }
                Write(dci.m_ndi[i] == 1 ? "dci_new" : "dci_retx", dci.m_mcs[i], role,
                      dci.m_rnti, dci.m_tbsSize[i]);
            }
        }
        next->SchedDlConfigInd(params);
    }
    void SchedUlConfigInd(const SchedUlConfigIndParameters& params) override
    {
        next->SchedUlConfigInd(params);
    }
};

std::array<ResourceTap, 2> resourceTaps;

void
AttachResourceTap(Ptr<LteEnbNetDevice> enb, unsigned i, bool shared)
{
    auto cc = DynamicCast<ComponentCarrierEnb>(enb->GetCcMap().at(0));
    auto& tap = resourceTaps.at(i);
    tap.cellIndex = i;
    tap.bandwidth = enb->GetDlBandwidth();
    tap.shared = shared;
    tap.next = cc->GetMac()->GetFfMacSchedSapUser();
    cc->GetFfMacScheduler()->SetFfMacSchedSapUser(&tap);
}

void
Grant(DlSchedulingCallbackInfo info)
{
    auto ms = Simulator::Now().GetMilliSeconds();
    if (ms >= 220 && ms < 460 && info.rnti == targetDevice->GetRrc()->GetRnti())
    {
        Write("mac", 0, 0, info.rnti, info.sizeTb1 + info.sizeTb2);
    }
}

void
Send(Ptr<Socket> socket, unsigned count, unsigned site, bool target)
{
    for (unsigned i = 0; i < count; ++i)
    {
        SeqTsHeader header;
        header.SetSeq(target ? targetSeq++ : competingSeq++);
        if (target && (admissionPolicy != "none" || gateBytes != 0) && Simulator::Now() < MilliSeconds(320))
        {
            senderDeadlines.emplace(header.GetSeq(), (Simulator::Now()+MilliSeconds(9)).GetMilliSeconds());
        }
        const unsigned bucket = Simulator::Now().GetMilliSeconds();
        if (target && admissionPolicy != "none" && bucket >= startSlot &&
            bucket < startSlot + arrivalSlots && plannedDeclines.at(bucket - startSlot) > 0)
        {
            --plannedDeclines.at(bucket - startSlot);
            Write("decline", header.GetSeq(), site, 0, bucket);
            continue;
        }
        auto packet = Create<Packet>(udpBytes - header.GetSerializedSize());
        packet->AddHeader(header);
        if (socket->Send(packet) != static_cast<int>(udpBytes))
        {
            NS_FATAL_ERROR("Unexpected UDP send result");
        }
        if (target && Simulator::Now() < MilliSeconds(cutover::REQUEST))
        {
            sourcePackets.emplace(header.GetSeq(), Simulator::Now() + MilliSeconds(12));
        }
        Write(target ? "tx" : "bg_tx", header.GetSeq(), site, 0, udpBytes);
    }
}

struct EdgePaths
{
    std::array<Time, 2> cpuFree{};
    std::array<Time, 2> wireFree{};
    std::array<unsigned, 2> cpuUs{};
    std::array<unsigned, 2> shapeUs{};
    unsigned seed = 0;
    bool maintenance = true;
    bool trafficInQueues = true;

    static uint32_t Mix(uint32_t value)
    {
        value ^= value >> 16;
        value *= 0x7feb352dU;
        value ^= value >> 15;
        value *= 0x846ca68bU;
        return value ^ (value >> 16);
    }

    void Background(unsigned site, unsigned slot)
    {
        const auto draw = Mix(seed + (slot * 2U + site) * 719U);
        const auto now = Simulator::Now();
        // Exogenous compute and cross-traffic work. No radio RNG is consumed.
        if (draw % 5U < 2U)
        {
            const unsigned elapsed = 100U + (draw >> 8) % 580U;
            cpuFree[site] = std::max(now, cpuFree[site]) + MicroSeconds(elapsed);
            Write("cpu_bg", slot, site, 0, elapsed);
        }
        if ((draw >> 12) % 5U == 0)
        {
            const unsigned elapsed = 80U + (draw >> 17) % 400U;
            wireFree[site] = std::max(now, wireFree[site]) + MicroSeconds(elapsed);
            Write("wire_bg", slot, site, 0, elapsed);
        }
    }

    void Release(Ptr<Socket> socket, unsigned count, unsigned site)
    {
        const auto now = Simulator::Now();
        for (unsigned i = 0; i < count; ++i)
        {
            const auto id = targetSeq++;
            const auto factor = 75U + Mix(seed ^ (id * 2917U)) % 51U;
            const unsigned compute = (cpuUs[site] * factor + 50U) / 100U;
            Write("app", id, site, 0, compute);
            if (now < MilliSeconds(cutover::REQUEST))
            {
                sourcePackets.emplace(id, now + MilliSeconds(12));
            }
            const auto serviceStart = std::max(cpuFree[site], now);
            cpuFree[site] = serviceStart + MicroSeconds(compute);
            Simulator::Schedule(serviceStart - now, [=, this] {
                Write("cpu_start", id, site, 0, compute);
            });
            Simulator::Schedule(cpuFree[site] - now, [=, this] {
                Write("cpu_done", id, site, 0, compute);
                const auto computeDone = Simulator::Now();
                const auto shapeStart = std::max(wireFree[site], computeDone);
                wireFree[site] = shapeStart + MicroSeconds(shapeUs[site]);
                Simulator::Schedule(wireFree[site] - computeDone, [=, this] {
                    if (maintenance && site == 0 && Simulator::Now() >= MilliSeconds(356))
                    {
                        Write("shutdown_drop", id, site, 0, udpBytes);
                        return;
                    }
                    SeqTsHeader header;
                    header.SetSeq(id);
                    auto packet = Create<Packet>(udpBytes - header.GetSerializedSize());
                    packet->AddHeader(header);
                    NS_ABORT_MSG_UNLESS(socket->Send(packet) == static_cast<int>(udpBytes),
                                       "SYS5 UDP send failed");
                    Write("tx", id, site, 0, udpBytes);
                });
            });
        }
    }

    void Snapshot() const
    {
        const auto now = Simulator::Now();
        for (unsigned site = 0; site < 2; ++site)
        {
            const auto cpu = std::max(now, cpuFree[site]) - now;
            const auto wire = std::max(now, wireFree[site]) - now;
            Write("edge_state", 0, site, cpu.GetNanoSeconds(), wire.GetNanoSeconds());
        }
    }
};

Ptr<Socket>
Sender(Ptr<Node> node, Ipv4Address destination, uint16_t port)
{
    auto socket = Socket::CreateSocket(node, UdpSocketFactory::GetTypeId());
    if (socket->Connect(InetSocketAddress(destination, port)) != 0)
    {
        NS_FATAL_ERROR("UDP sender connect failed");
    }
    return socket;
}
} // namespace

int
main(int argc, char** argv)
{
    unsigned distance = 120;
    unsigned rate = 3;
    unsigned bgMode = 1;
    uint64_t run = 1;
    std::string scheduler = "rr";
    std::string fading;
    bool probe = false;
    bool tap = true;
    bool shared = false;
    bool phyErrors = false;
    bool harq = false;
    unsigned bandwidth = 25;
    unsigned prefill = 0;
    unsigned olderSlots = 0;
    unsigned latePackets = 32;
    int burstShift = 0;
    bool eventReceiver = false;
    bool localExpiry = false;
    unsigned rngSeed = 7122026;
    unsigned cqiCap = 15;
    bool partialRbg = false;
    bool sharedSpare = false;
    std::string route = "always";
    unsigned waitLimit = 8;
    unsigned threshold = 2120;
    unsigned lookback = 8;
    unsigned serviceMargin = 100;
    std::string loanMode = "none";
    unsigned loanBudget = 0;
    unsigned loanGroups = 0;
    bool loanCap = false;
    bool loanFit = false;
    bool retireGate = false;
    unsigned roundTripUs = 1000;
    bool loseRetirement = false;
    unsigned loanEnd = 368;
    unsigned sourceReserve = 16;
    bool ackOnly = false;
    bool macDrain = false;
    unsigned macGapUs = 0;
    unsigned loanThreshold = 2120;
    unsigned loanFixedStart = 334;
    unsigned controlDelayUs = 0;
    bool sys5 = false;
    bool sys5Stay = false;
    unsigned edgeProfile = 0;

    unsigned modelBytes = 2240;
    unsigned maxDeclines = 10;

    std::string feedbackPath;
    CommandLine cmd(__FILE__);
    cmd.AddValue("distance", "UE distance in metres", distance);
    cmd.AddValue("rate", "Base target packets per millisecond in the change window", rate);
    cmd.AddValue("background", "Competing load activity: 0 stable or 1 burst", bgMode);
    cmd.AddValue("run", "RNG run", run);
    cmd.AddValue("scheduler", "rr or pf", scheduler);
    cmd.AddValue("fading", "ns-3 fading trace path; empty means no fast fading", fading);
    cmd.AddValue("probe", "Saturated target traffic", probe);
    cmd.AddValue("tap", "Connect passive RLC and PDCP SAP taps", tap);
    cmd.AddValue("shared", "If true both UEs attach to one cell", shared);
    cmd.AddValue("bandwidth", "DL bandwidth per cell, PRBs", bandwidth);
    cmd.AddValue("phyErrors", "Enable both data and control error models", phyErrors);
    cmd.AddValue("harq", "Enable RR scheduler HARQ", harq);
    cmd.AddValue("prefill", "0 warmup, 1 early burst, 2 late burst", prefill);
    cmd.AddValue("rngSeed", "ns-3 seed for experiment split", rngSeed);
    cmd.AddValue("cqiCap", "Cap already-received P10 CQI on the protected carrier", cqiCap);
    cmd.AddValue("feedbackPath", "Write eNB MAC SAP reports to a separate CSV", feedbackPath);
    cmd.AddValue("partialRbg", "Use the last partial RBG on the protected carrier", partialRbg);
    cmd.AddValue("admission", "none, prefix, early, or burst", admissionPolicy);
    cmd.AddValue("modelBytes", "Planned payload service per opportunity", modelBytes);
    cmd.AddValue("maxDeclines", "Additional bound on counted deadline misses", maxDeclines);
    cmd.AddValue("sharedSpare", "Assign otherwise unused group to target on a shared cell", sharedSpare);
    cmd.AddValue("gateBytes", "Activate shared option at cutover only at this old backlog", gateBytes);
    cmd.AddValue("backoff", "Decrease MCS during the initial drain", backoff);
    cmd.AddValue("activateDelay", "Delay radio activation from decision, microseconds", activateDelay);
    cmd.AddValue("capacityGuard", "Preserve the unexpanded grant TBS", capacityGuard);
    cmd.AddValue("route", "always, fixed, queue, or predict", route);
    cmd.AddValue("waitLimit", "Maximal extension or fixed shift in ms", waitLimit);
    cmd.AddValue("threshold", "Bytes for queue or prediction rule", threshold);
    cmd.AddValue("lookback", "Past grant samples to average", lookback);
    cmd.AddValue("serviceMargin", "Use at most this percentage of observed grant bytes", serviceMargin);
    cmd.AddValue("controlDelayUs", "Age of observation at decision in microseconds", controlDelayUs);
    cmd.AddValue("loanMode", "none, fixed, plan, queue, or joint", loanMode);
    cmd.AddValue("loanBudget", "Maximum loan grants in ms", loanBudget);
    cmd.AddValue("loanGroups", "Loan 3-PRB groups from the competing bearer", loanGroups);
    cmd.AddValue("loanThreshold", "Byte threshold for backlog-driven loan", loanThreshold);
    cmd.AddValue("loanFixedStart", "Start time for fixed-window loan", loanFixedStart);
    cmd.AddValue("loanCap", "Cap a borrowed-grant transport block at 2385 bytes", loanCap);
    cmd.AddValue("loanFit", "Keep modeled competitor transmit backlog covered", loanFit);
    cmd.AddValue("retireGate", "Wait for retired incumbent work", retireGate);
    cmd.AddValue("roundTripUs", "Explicit two-leg notification flight time", roundTripUs);
    cmd.AddValue("loseRetirement", "Drop the UE retirement notification", loseRetirement);
    cmd.AddValue("loanEnd", "Exclusive end slot for new loan", loanEnd);
    cmd.AddValue("sourceReserve", "Rival backlog full-TB byte margin", sourceReserve);
    cmd.AddValue("ackOnly", "Require confirmed retirement without expiry fallback", ackOnly);
    cmd.AddValue("macDrain", "Use RLC TX drain as retirement heuristic", macDrain);
    cmd.AddValue("macGapUs", "Cooling time after last old MAC fragment", macGapUs);
    cmd.AddValue("olderSlots", "Move the old burst earlier by this many slots", olderSlots);
    cmd.AddValue("latePackets", "Size of controlled inherited burst", latePackets);
    cmd.AddValue("burstShift", "Shift new traffic pulse without changing its mass", burstShift);
    cmd.AddValue("eventReceiver", "Use instantaneous event-driven receiver reference", eventReceiver);
    cmd.AddValue("localExpiry", "Use sender-known last admitted deadline without feedback", localExpiry);
    cmd.AddValue("sys5", "Run application-release anchored SYS5", sys5);
    cmd.AddValue("sys5Stay", "Keep A on beyond the maintenance window for diagnostic only", sys5Stay);
    cmd.AddValue("edgeProfile", "SYS5 Edge path fixture, 0 through 3", edgeProfile);
    cmd.Parse(argc, argv);
    NS_ABORT_MSG_UNLESS(!sys5 || (admissionPolicy == "none" && gateBytes == 0 && shared &&
                         sharedSpare && !retireGate && !localExpiry && !macDrain &&
                         tap && !probe && edgeProfile <= 4 && route == "fixed"),
                       "Invalid SYS5 configuration");
    const std::array<std::array<unsigned,2>,5> cpuProfiles = {{{95,95},{60,130},{130,60},{55,150},{0,0}}};
    const std::array<std::array<unsigned,2>,5> wireProfiles = {{{75,75},{135,55},{55,135},{165,55},{0,0}}};
    const std::array<std::array<unsigned,2>,5> propProfiles = {{{400,400},{800,400},{400,800},{900,400},{400,900}}};
    EdgePaths edge;
    if (sys5)
    {
        edge.cpuUs = cpuProfiles.at(edgeProfile);
        edge.shapeUs = wireProfiles.at(edgeProfile);
        edge.seed = static_cast<unsigned>(run);
        edge.maintenance = !sys5Stay;
        edge.trafficInQueues = edgeProfile != 4;
        radioOpened = true;
    }
    NS_ABORT_MSG_UNLESS(olderSlots <= 4 && burstShift >= -8 && burstShift <= 8 &&
                        (!eventReceiver || roundTripUs == 0), "Invalid SYS4 parameters");
    NS_ABORT_MSG_UNLESS(macGapUs <= 4000 && (!macDrain || !retireGate), "Invalid MAC guard");
    NS_ABORT_MSG_UNLESS(roundTripUs <= 8000 && loanEnd >= 348 && loanEnd <= 368 &&
                         sourceReserve <= 2048 && (!retireGate || (route == "always" && waitLimit == 0)),
                        "Invalid protection parameters");
    NS_ABORT_MSG_UNLESS(loanGroups <= 5 && loanBudget <= 44 && loanFixedStart >= 324
                         && (loanGroups == 0 || sharedSpare) &&
                         (loanMode == "none" || loanMode == "fixed" || loanMode == "plan" ||
                          loanMode == "queue" || loanMode == "joint"), "Invalid PRB loan");
    NS_ABORT_MSG_UNLESS((route == "always" || route == "fixed" || route == "queue" || route == "predict")
                       && waitLimit <= 8 && lookback >= 1 && lookback <= 16 && serviceMargin <= 100
                       && controlDelayUs <= 3000, "Invalid cutover policy");
    NS_ABORT_MSG_UNLESS(admissionPolicy == "none" || admissionPolicy == "prefix" ||
                       admissionPolicy == "early" || admissionPolicy == "burst", "Invalid admission policy");
    NS_ABORT_MSG_UNLESS(admissionPolicy == "none" || tap, "Admission needs the RLC boundary tap");

    NS_ABORT_MSG_UNLESS(1 <= cqiCap && cqiCap <= 15, "Invalid CQI ceiling");
    NS_ABORT_MSG_UNLESS((cqiCap == 15 && feedbackPath.empty()) || (!shared && scheduler == "rr"),
                       "Feedback experiment requires dedicated protected carrier and RR");
    std::ofstream feedbackStream;
    if (!feedbackPath.empty())
    {
        feedbackStream.open(feedbackPath);
        NS_ABORT_MSG_UNLESS(feedbackStream.good(), "Could not open feedback sidecar");
        feedbackStream << "kind,t_ns,rnti,process,value,forwarded\n";
    }
    RadioSapTap radioTap;
    RngSeedManager::SetSeed(rngSeed);
    RngSeedManager::SetRun(run);

    NS_ABORT_MSG_UNLESS((bandwidth == 25 || bandwidth == 50) && (shared || bandwidth == 25),
                       "Invalid bandwidth or topology");
    NS_ABORT_MSG_UNLESS(prefill <= 2, "Unknown prefill scenario");
    Config::SetDefault("ns3::RrFfMacScheduler::HarqEnabled", BooleanValue(harq));
    Config::SetDefault("ns3::LteSpectrumPhy::DataErrorModelEnabled", BooleanValue(phyErrors));
    Config::SetDefault("ns3::LteSpectrumPhy::CtrlErrorModelEnabled", BooleanValue(phyErrors));
    Config::SetDefault("ns3::LteRlcUm::MaxTxBufferSize", UintegerValue(262144));
    // Discard-on-HOL is disabled by default; TxDrop then identifies finite-buffer drops.
    Config::SetDefault("ns3::LteRlcUm::EnablePdcpDiscarding", BooleanValue(false));
    auto epc = CreateObject<PointToPointEpcHelper>();
    auto lte = CreateObject<LteHelper>();
    lte->SetEpcHelper(epc);
    lte->SetSchedulerType(scheduler == "pf" ? "ns3::PfFfMacScheduler" : "ns3::RrFfMacScheduler");
    lte->SetEnbDeviceAttribute("DlBandwidth", UintegerValue(bandwidth));
    lte->SetEnbDeviceAttribute("UlBandwidth", UintegerValue(25));
    if (!fading.empty())
    {
        lte->SetAttribute("FadingModel", StringValue("ns3::TraceFadingLossModel"));
        lte->SetFadingModelAttribute("TraceFilename", StringValue(fading));
        lte->SetFadingModelAttribute("TraceLength", TimeValue(Seconds(10)));
        lte->SetFadingModelAttribute("SamplesNum", UintegerValue(10000));
        lte->SetFadingModelAttribute("WindowSize", TimeValue(Seconds(0.5)));
        lte->SetFadingModelAttribute("RbNum", UintegerValue(100));
    }
    auto pgw = epc->GetPgwNode();
    NodeContainer replicas;
    replicas.Create(2);
    InternetStackHelper internet;
    internet.Install(replicas);
    PointToPointHelper wire;
    wire.SetDeviceAttribute("DataRate", StringValue("1Gb/s"));
    Ipv4StaticRoutingHelper routing;
    for (unsigned i = 0; i < replicas.GetN(); ++i)
    {
        wire.SetChannelAttribute("Delay", TimeValue(MicroSeconds(sys5 ? propProfiles.at(edgeProfile).at(i) : (i == 0 ? 400 : 900))));
        auto link = wire.Install(NodeContainer(pgw, replicas.Get(i)));
        Ipv4AddressHelper address;
        address.SetBase(i == 0 ? "1.0.0.0" : "2.0.0.0", "255.255.255.0");
        address.Assign(link);
        routing.GetStaticRouting(replicas.Get(i)->GetObject<Ipv4>())
            ->AddNetworkRouteTo(Ipv4Address("7.0.0.0"), Ipv4Mask("255.0.0.0"), 1);
    }
    NodeContainer enb, ue;
    enb.Create(shared ? 1 : 2);
    ue.Create(2);
    auto positions = CreateObject<ListPositionAllocator>();
    positions->Add(Vector(0, 0, 20));
    if (!shared)
    {
        positions->Add(Vector(0, 0, 20));
    }
    positions->Add(Vector(distance, 0, 1.5));
    positions->Add(Vector(150, 30, 1.5));
    MobilityHelper mobility;
    mobility.SetPositionAllocator(positions);
    mobility.SetMobilityModel("ns3::ConstantPositionMobilityModel");
    mobility.Install(enb);
    mobility.Install(ue);
    lte->SetEnbDeviceAttribute("DlEarfcn", UintegerValue(100));
    lte->SetEnbDeviceAttribute("UlEarfcn", UintegerValue(18100));
    auto enbDevices = lte->InstallEnbDevice(NodeContainer(enb.Get(0)));
    if (!shared)
    {
        lte->SetEnbDeviceAttribute("DlEarfcn", UintegerValue(600));
        lte->SetEnbDeviceAttribute("UlEarfcn", UintegerValue(18600));
        enbDevices.Add(lte->InstallEnbDevice(NodeContainer(enb.Get(1))));
    }
    if (partialRbg)
    {
        NS_ABORT_MSG_UNLESS(!shared && scheduler == "rr" && bandwidth == 25, "Unsupported partial-RBG scope");
        auto enb0 = DynamicCast<LteEnbNetDevice>(enbDevices.Get(0));
        auto cc0 = DynamicCast<ComponentCarrierEnb>(enb0->GetCcMap().at(0));
        using EnablePartial = void (*)(const FfMacScheduler*);
        auto enable = reinterpret_cast<EnablePartial>(dlsym(RTLD_DEFAULT, "CutoverEnablePartialRbg"));
        NS_ABORT_MSG_UNLESS(enable, "Partial RBG patch library unavailable");
        enable(PeekPointer(cc0->GetFfMacScheduler()));
    }
    const auto ueDevices = lte->InstallUeDevice(ue);
    targetDevice = DynamicCast<LteUeNetDevice>(ueDevices.Get(0));
    competingDevice = DynamicCast<LteUeNetDevice>(ueDevices.Get(1));
    internet.Install(ue);
    const auto addresses = epc->AssignUeIpv4Address(ueDevices);
    for (unsigned i = 0; i < ue.GetN(); ++i)
    {
        routing.GetStaticRouting(ue.Get(i)->GetObject<Ipv4>())
            ->SetDefaultRoute(epc->GetUeDefaultGatewayAddress(), 1);
        lte->Attach(ueDevices.Get(i), enbDevices.Get(shared ? 0 : i));
    }
    for (unsigned i = 0; i < enbDevices.GetN(); ++i)
    {
        lte->AssignStreams(NetDeviceContainer(enbDevices.Get(i)), 10 + 80 * i);
        AttachResourceTap(DynamicCast<LteEnbNetDevice>(enbDevices.Get(i)), i, shared);
    }
    if (cqiCap < 15 || feedbackStream.is_open())
    {
        auto enb = DynamicCast<LteEnbNetDevice>(enbDevices.Get(0));
        auto cc = DynamicCast<ComponentCarrierEnb>(enb->GetCcMap().at(0));
        radioTap.next = cc->GetFfMacScheduler()->GetFfMacSchedSapProvider();
        radioTap.widebandCap = static_cast<uint8_t>(cqiCap);
        if (feedbackStream.is_open())
        {
            radioTap.trace = &feedbackStream;
        }
        cc->GetMac()->SetFfMacSchedSapProvider(&radioTap);
    }
    std::function<void()> enableSpare;
    if (sharedSpare)
    {
        NS_ABORT_MSG_UNLESS(shared && bandwidth == 50 && scheduler == "rr", "Shared50 needed");
        auto enb0 = DynamicCast<LteEnbNetDevice>(enbDevices.Get(0));
        auto cc0 = DynamicCast<ComponentCarrierEnb>(enb0->GetCcMap().at(0));
        using Spare = void (*)(const FfMacScheduler*, uint16_t);
        auto enable = reinterpret_cast<Spare>(dlsym(RTLD_DEFAULT, "CutoverEnableSharedSpare"));
        NS_ABORT_MSG_UNLESS(enable, "Shared RBG patch library unavailable");
        using Guard = void (*)(const FfMacScheduler*, unsigned, bool);
        auto guard = reinterpret_cast<Guard>(dlsym(RTLD_DEFAULT, "CutoverSetGuard"));
        NS_ABORT_MSG_UNLESS(guard, "Guard patch library unavailable");
        enableSpare = [enable, guard, cc0] {
            const auto rnti = targetDevice->GetRrc()->GetRnti();
            NS_ABORT_MSG_UNLESS(rnti, "Protected UE not attached");
            const auto scheduler = PeekPointer(cc0->GetFfMacScheduler());
            enable(scheduler, rnti);
            if (backoff)
            {
                guard(scheduler, backoff, capacityGuard);
            }
        };
        if (!gateBytes)
        {
            Simulator::Schedule(MilliSeconds(210), [enableSpare] { enableSpare(); });
        }
    }
    lte->AssignStreams(NetDeviceContainer(ueDevices.Get(0)), 200);
    lte->AssignStreams(NetDeviceContainer(ueDevices.Get(1)), 300);
    auto sink = Socket::CreateSocket(ue.Get(0), UdpSocketFactory::GetTypeId());
    sink->Bind(InetSocketAddress(Ipv4Address::GetAny(), targetPort));
    sink->SetRecvCallback(MakeCallback(&Receive));
    auto crossSink = Socket::CreateSocket(ue.Get(1), UdpSocketFactory::GetTypeId());
    crossSink->Bind(InetSocketAddress(Ipv4Address::GetAny(), crossPort));
    crossSink->SetRecvCallback(MakeCallback(&ReceiveCompeting));
    std::array<Ptr<Socket>, 2> sources = {Sender(replicas.Get(0), addresses.GetAddress(0), targetPort),
                                         Sender(replicas.Get(1), addresses.GetAddress(0), targetPort)};
    auto competitor = Sender(replicas.Get(0), addresses.GetAddress(1), crossPort);
    DynamicCast<LteEnbNetDevice>(enbDevices.Get(0))->GetMac()->TraceConnectWithoutContext(
        "DlScheduling", MakeCallback(&Grant));

    std::cout << "kind,t_ns,seq,site,rnti,bytes\n";
    if (tap)
    {
        Simulator::Schedule(MilliSeconds(210), &ConnectTaps,
                            DynamicCast<LteEnbNetDevice>(enbDevices.Get(0)));
    }
    auto jitter = CreateObject<UniformRandomVariable>();
    jitter->SetStream(333);
    const unsigned bgShift = jitter->GetInteger(0, 4);
    const unsigned shapeShift = jitter->GetInteger(0, 3);
    if (sys5)
    {
        Simulator::Schedule(MilliSeconds(336), [&edge] { edge.Snapshot(); });
    }
    for (unsigned t = 220; t < 404; ++t)
    {
        if (sys5 && edge.trafficInQueues)
        {
            Simulator::Schedule(MilliSeconds(t) + MicroSeconds(60), [&edge, t] {
                edge.Background(0, t);
                edge.Background(1, t);
            });
        }
        const unsigned contest = bgMode == 0 ? 2 : (t >= startSlot + 8 + bgShift &&
                                                        t < startSlot + 28 + bgShift
                                                    ? 12
                                                    : 1);
        Simulator::Schedule(MilliSeconds(t) + MicroSeconds(110), &Send, competitor, contest, 0, false);
        if (!probe && t >= startSlot + arrivalSlots)
        {
            continue;
        }
        unsigned packets = probe ? 30 : 1;
        if (!probe && ((prefill == 1 && t == 317 - olderSlots) || (prefill == 2 && t == 319 - olderSlots)))
        {
            packets += prefill == 1 ? 8U : latePackets;
        }
        if (!probe && t >= startSlot)
        {
            const int phase = static_cast<int>(t - startSlot) - burstShift;
            packets = rate + (phase >= 14 + static_cast<int>(shapeShift) && phase < 22 + static_cast<int>(shapeShift) ? 3 : 0);
        }
        if (!probe && t >= startSlot)
        {
            Write("plan", t, 0, 0, packets);
            plannedArrivals.at(t - startSlot) = packets;
            plannedHorizons.at(t - startSlot) = 9;

        }
        Simulator::Schedule(MilliSeconds(t) + MicroSeconds(220), [sources, packets, sys5, &edge] {
            if (sys5)
            {
                edge.Release(sources[activeSite], packets, activeSite);
            }
            else
            {
                Send(sources[activeSite], packets, activeSite, true);
            }
        });
    }
    if (admissionPolicy != "none" || gateBytes != 0)
    {
        for (unsigned& horizon : plannedHorizons) if (horizon == 0) horizon = 9;
        Simulator::Schedule(MilliSeconds(320) + NanoSeconds(100), [modelBytes, maxDeclines, enableSpare] {
            unsigned oldBytes = 0;
            for (const auto& [seq, sdu] : pendingAtTx)
            {
                oldBytes += sdu.bytes;
            }
            if (gateBytes)
            {
                const bool open = oldBytes >= gateBytes;
                radioOpened = open;
                Write("gate", open, 0, 0, oldBytes);
                if (open && enableSpare)
                {
                    Simulator::Schedule(MicroSeconds(activateDelay), [enableSpare] { enableSpare(); });
                }
            }
            if (!gateBytes || oldBytes >= gateBytes)
            {
                plannedDeclines = DecideDeclines(plannedArrivals, plannedHorizons, pendingAtTx, modelBytes, admissionPolicy, maxDeclines);
            }
            Write("decision", pendingAtTx.size(), 0, 0, oldBytes);
        });
    }
    for (unsigned t = cutover::REQUEST; t <= cutover::REQUEST + waitLimit; ++t)
    {
        const Time decisionTime = MilliSeconds(t) + NanoSeconds(100);
        Simulator::Schedule(decisionTime - MicroSeconds(controlDelayUs), [=] {
            unsigned service = 0;
            unsigned count = 0;
            const unsigned observed = Simulator::Now().GetMilliSeconds();
            for (unsigned k = observed - lookback; k < observed; ++k)
            {
                const auto grant = grantBytes.find(k);
                if (grant != grantBytes.end())
                {
                    service += grant->second;
                    ++count;
                }
            }
            service = count ? service * serviceMargin / (100 * count) : 0;
            const unsigned backlog = txBacklogBytes;
            Simulator::Schedule(decisionTime - Simulator::Now(), [=] {
                if (activeSite || sys5Stay)
                {
                    return;
                }
                const auto action = cutover::Choose(route, t, waitLimit, backlog, service,
                                                    threshold, plannedArrivals);
                Write("observe", backlog, static_cast<unsigned>(action), count, service);
                if (action != cutover::Event::Wait)
                {
                    activeSite = 1;
                    Write("switch", t, static_cast<unsigned>(action), 0, t - cutover::REQUEST);
                }
            });
        });
    }
    if (retireGate)
    {
        const Time sent = MilliSeconds(cutover::REQUEST) + NanoSeconds(101);
        const Time leg1 = MicroSeconds(roundTripUs / 2);
        const Time leg2 = MicroSeconds(roundTripUs - roundTripUs / 2);
        Simulator::Schedule(sent, [=] {
            std::map<uint32_t,Time> inherited;
            for (const auto& [id,deadline] : sourcePackets)
            {
                if (sent < deadline)
                {
                    inherited.emplace(id, deadline);
                }
            }
            // IDs accompany the request. Deadlines are represented by the original
            // release clock plus the common 12-ms SLA.
            Write("request", inherited.size(), 0, 0, 16 + 8 * inherited.size());
            auto sentAck = std::make_shared<bool>(false);
            const auto evaluate = [=] {
                if (*sentAck) { return; }
                unsigned examined = 0;
                bool ready = true;
                const auto tick = std::chrono::steady_clock::now();
                for (const auto& [id,deadline] : inherited)
                {
                    ++examined;
                    if (Simulator::Now() <= deadline && !reassembled.contains(id))
                    {
                        ready = false;
                        break;
                    }
                }
                const auto end = std::chrono::steady_clock::now();
                Write("scan", examined, ready, 0,
                      std::chrono::duration_cast<std::chrono::nanoseconds>(end - tick).count());
                if (!ready) { return; }
                *sentAck = true;
                Write("retired", inherited.size(), 0, 0, 16);
                if (!loseRetirement)
                {
                    Simulator::Schedule(leg2, [=] {
                        signalSeen = true;
                        Write("retired_rx", inherited.size(), 0, 0, 16);
                    });
                }
            };
            if (eventReceiver)
            {
                checkReadiness = evaluate;
                evaluate();
                for (const auto& item : inherited)
                {
                    Simulator::Schedule(item.second - Simulator::Now() + NanoSeconds(1), evaluate);
                }
            }
            else
            {
                for (unsigned k=0; k<=48; ++k)
                {
                    Simulator::Schedule(leg1 + k*MicroSeconds(250), evaluate);
                }
            }
        });
    }
    if (loanGroups)
    {
        auto enb = DynamicCast<LteEnbNetDevice>(enbDevices.Get(0));
        auto cc = DynamicCast<ComponentCarrierEnb>(enb->GetCcMap().at(0));
        using SetLoan = void (*)(const FfMacScheduler*, unsigned, bool, bool, unsigned);
        auto setLoan = reinterpret_cast<SetLoan>(dlsym(RTLD_DEFAULT, "CutoverSetLoan"));
        NS_ABORT_MSG_UNLESS(setLoan, "Loan patch unavailable");
        auto remaining = std::make_shared<unsigned>(loanBudget);
        for (unsigned t = 324; t <= 368; ++t)
        {
            // The event occurs before the named TTI's scheduling trigger.
            Simulator::Schedule(MilliSeconds(t) - NanoSeconds(10), [=] {
                bool burst = false;
                for (unsigned u=t; u<t+3 && u<368; ++u)
                {
                    burst = burst || plannedArrivals.at(u-startSlot) > rate;
                }
                const bool backed = txBacklogBytes >= loanThreshold;
                const bool inWindow = loanMode == "fixed" ? t >= loanFixedStart :
                    loanMode == "plan" ? burst : loanMode == "queue" ? backed :
                    loanMode == "joint" ? burst && backed : false;
                const Time now = Simulator::Now();
                const bool deadlinesElapsed = sourcePackets.empty() ||
                    sourcePackets.rbegin()->second < now;
                bool openFromMac = true;
                if (macDrain)
                {
                    openFromMac = t >= cutover::REQUEST && (deadlinesElapsed ||
                        lastOldData + MicroSeconds(macGapUs) <= now);
                    if (openFromMac)
                    {
                        for (const auto& [id,deadline] : sourcePackets)
                        {
                            if (now <= deadline && (!oldIngress.contains(id) || txBacklog.contains(id)))
                            {
                                openFromMac = false;
                                break;
                            }
                        }
                    }
                }
                const bool runGate = (!localExpiry || (t >= cutover::REQUEST && deadlinesElapsed)) && openFromMac && (!retireGate || (t >= cutover::REQUEST &&
                    (signalSeen || (!ackOnly && deadlinesElapsed))));
                const bool enabled = radioOpened && t >= loanFixedStart && t < loanEnd &&
                    *remaining > 0 && inWindow && runGate;
                if (enabled)
                {
                    --*remaining;
                }
                setLoan(PeekPointer(cc->GetFfMacScheduler()), enabled ? loanGroups : 0, loanCap, loanFit, sourceReserve);
                Write("loan", t, enabled, *remaining, txBacklogBytes);
            });
        }
    }
    Simulator::Stop(MilliSeconds(460));
    Simulator::Run();
    Simulator::Destroy();
}
