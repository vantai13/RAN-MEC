#include "ns3/core-module.h"
#include "ns3/network-module.h"

#include <iostream>
#include <vector>

using namespace ns3;

namespace
{
class SeqTag : public Tag
{
  public:
    static TypeId GetTypeId()
    {
        static const TypeId tid = TypeId("ns3::P6FixtureSequence").SetParent<Tag>().AddConstructor<SeqTag>();
        return tid;
    }
    TypeId GetInstanceTypeId() const override { return GetTypeId(); }
    uint32_t GetSerializedSize() const override { return sizeof(uint32_t); }
    void Serialize(TagBuffer start) const override { start.WriteU32(id); }
    void Deserialize(TagBuffer start) override { id = start.ReadU32(); }
    void Print(std::ostream& output) const override { output << id; }
    uint32_t id = 0;
};

class Fixture
{
  public:
    Fixture(unsigned id, unsigned initial, unsigned arrivalSlots)
        : m_id(id), m_initial(initial), m_eligibleOffset(initial), m_arrivalSlots(arrivalSlots)
    {
        m_queue = CreateObject<DropTailQueue<Packet>>();
        m_queue->SetMaxSize(QueueSize("10000p"));
    }

    void Populate()
    {
        for (unsigned p = 0; p < m_initial; ++p)
        {
            Enqueue();
        }
    }

    void RunSlot(unsigned t, unsigned arrivals, unsigned capacity)
    {
        NS_ABORT_MSG_UNLESS(t == unsigned(Simulator::Now().GetMilliSeconds()), "Fixture clock mismatch");
        NS_ABORT_MSG_UNLESS(t < m_arrivalSlots || arrivals == 0, "Arrival outside fixture horizon");
        Emit("offered", t, capacity, m_queue->GetNPackets());
        for (unsigned p = 0; p < arrivals; ++p)
        {
            unsigned id = Enqueue();
            Emit("in", t, id - m_eligibleOffset, 0);
        }
        for (unsigned p = 0; p < capacity && !m_queue->IsEmpty(); ++p)
        {
            auto packet = m_queue->Dequeue();
            SeqTag sequence;
            NS_ABORT_MSG_UNLESS(packet->PeekPacketTag(sequence), "Lost packet identity");
            if (sequence.id >= m_eligibleOffset)
            {
                Emit("out", t, sequence.id - m_eligibleOffset, 0);
            }
        }
    }

  private:
    unsigned Enqueue()
    {
        auto packet = Create<Packet>(530);
        SeqTag sequence;
        sequence.id = m_next++;
        packet->AddPacketTag(sequence);
        NS_ABORT_MSG_UNLESS(m_queue->Enqueue(packet), "Unexpected fixture packet drop");
        return sequence.id;
    }

    void Emit(const char* kind, unsigned t, unsigned item, unsigned backlog)
    {
        std::cout << m_id << ',' << kind << ',' << t << ',' << item << ',' << backlog << '\n';
    }

    unsigned m_id, m_initial, m_eligibleOffset, m_arrivalSlots;
    unsigned m_next = 0;
    Ptr<DropTailQueue<Packet>> m_queue;
};
} // namespace

int
main()
{
    std::cout << "case,kind,t,item,backlog\n";
    unsigned id = 0, initial = 0, n = 0, horizon = 0;
    while (std::cin >> id >> initial >> n >> horizon)
    {
        NS_ABORT_MSG_UNLESS(0 < n && n <= horizon && horizon < 1000, "Invalid dimensions");
        std::vector<unsigned> arrivals(horizon, 0), capacities(horizon);
        for (unsigned i = 0; i < n; ++i)
        {
            NS_ABORT_MSG_UNLESS(bool(std::cin >> arrivals[i]), "Incomplete arrival list");
        }
        for (auto& capacity : capacities)
        {
            NS_ABORT_MSG_UNLESS(bool(std::cin >> capacity), "Incomplete service list");
        }
        Fixture fixture(id, initial, n);
        fixture.Populate();
        for (unsigned t = 0; t < horizon; ++t)
        {
            Simulator::Schedule(MilliSeconds(t), &Fixture::RunSlot, &fixture, t, arrivals[t], capacities[t]);
        }
        Simulator::Run();
        Simulator::Destroy();
    }
    NS_ABORT_MSG_UNLESS(std::cin.eof(), "Invalid numeric case data");
}
