#pragma once

#include "ns3/core-module.h"
#include "ns3/ff-mac-sched-sap.h"

#include <algorithm>
#include <cstdint>
#include <ostream>

class RadioSapTap final : public ns3::FfMacSchedSapProvider
{
  public:
    ns3::FfMacSchedSapProvider* next = nullptr;
    std::ostream* trace = nullptr;
    uint8_t widebandCap = 15;
    unsigned maxQueueBytes = 0;
    unsigned reactMs = 0;
    uint32_t recentQueueBytes = 0;
    ns3::Time lastNack = ns3::Seconds(-1);
    bool reactOnly = false;

    void SchedDlRlcBufferReq(const SchedDlRlcBufferReqParameters& params) override
    {
        if (params.m_logicalChannelIdentity > 2)
        {
            recentQueueBytes = params.m_rlcTransmissionQueueSize;
        }
        next->SchedDlRlcBufferReq(params);
    }

    void SchedDlPagingBufferReq(const SchedDlPagingBufferReqParameters& params) override
    {
        next->SchedDlPagingBufferReq(params);
    }

    void SchedDlMacBufferReq(const SchedDlMacBufferReqParameters& params) override
    {
        next->SchedDlMacBufferReq(params);
    }

    void SchedDlTriggerReq(const SchedDlTriggerReqParameters& params) override
    {
        for (const auto& reply : params.m_dlInfoList)
        {
            for (std::size_t block = 0; block < reply.m_harqStatus.size(); ++block)
            {
                if (reply.m_harqStatus[block] == ns3::DlInfoListElement_s::NACK)
                {
                    lastNack = ns3::Simulator::Now();
                }
                if (!trace)
                {
                    continue;
                }
                *trace << "harq," << ns3::Simulator::Now().GetNanoSeconds() << ',' << reply.m_rnti
                       << ',' << static_cast<unsigned>(reply.m_harqProcessId) << ',' << block << ','
                       << static_cast<unsigned>(reply.m_harqStatus.at(block)) << '\n';
            }
        }
        next->SchedDlTriggerReq(params);
    }

    void SchedDlRachInfoReq(const SchedDlRachInfoReqParameters& params) override
    {
        next->SchedDlRachInfoReq(params);
    }

    void SchedDlCqiInfoReq(const SchedDlCqiInfoReqParameters& params) override
    {
        auto forwarded = params;
        for (auto& feedback : forwarded.m_cqiList)
        {
            if (feedback.m_cqiType != ns3::CqiListElement_s::P10 || feedback.m_wbCqi.empty())
            {
                continue;
            }
            auto& cqi = feedback.m_wbCqi[0];
            const auto reported = cqi;
            const bool queueHasRoom = maxQueueBytes == 0 || recentQueueBytes <= maxQueueBytes;
            const bool duringBackoff = !reactOnly ||
                ns3::Simulator::Now() - lastNack <= ns3::MilliSeconds(reactMs);
            if (queueHasRoom && duringBackoff)
            {
                cqi = std::min(cqi, widebandCap);
            }
            if (trace)
            {
                *trace << "cqi," << ns3::Simulator::Now().GetNanoSeconds() << ',' << feedback.m_rnti
                       << ",0," << static_cast<unsigned>(reported) << ','
                       << static_cast<unsigned>(cqi) << '\n';
            }
        }
        next->SchedDlCqiInfoReq(forwarded);
    }

    void SchedUlTriggerReq(const SchedUlTriggerReqParameters& params) override
    {
        next->SchedUlTriggerReq(params);
    }

    void SchedUlNoiseInterferenceReq(const SchedUlNoiseInterferenceReqParameters& params) override
    {
        next->SchedUlNoiseInterferenceReq(params);
    }

    void SchedUlSrInfoReq(const SchedUlSrInfoReqParameters& params) override
    {
        next->SchedUlSrInfoReq(params);
    }

    void SchedUlMacCtrlInfoReq(const SchedUlMacCtrlInfoReqParameters& params) override
    {
        next->SchedUlMacCtrlInfoReq(params);
    }

    void SchedUlCqiInfoReq(const SchedUlCqiInfoReqParameters& params) override
    {
        next->SchedUlCqiInfoReq(params);
    }
};
