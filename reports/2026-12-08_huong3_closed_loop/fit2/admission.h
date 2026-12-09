#pragma once

#include <algorithm>
#include <array>
#include <cstdint>
#include <limits>
#include <map>
#include <string>
#include <vector>

struct PendingSdu
{
    int lastSubmit;
    unsigned bytes;
};

// Slots are those that end the respective half-open arrival buckets.
std::array<unsigned, 48>
DecideDeclines(const std::array<unsigned, 48>& arrivals,
               const std::array<unsigned, 48>& horizons,
               const std::map<uint32_t, PendingSdu>& old,
               unsigned bytesPerSlot,
               const std::string& policy,
               unsigned maxDeclines)
{
    constexpr int start = 320;
    constexpr int count = 48;
    constexpr int horizon = 9;
    constexpr unsigned unit = 530;
    std::array<unsigned, count> drop{};
    if (policy == "none" || old.empty())
    {
        return drop;
    }
    std::array<unsigned, count + horizon> capacity{};
    capacity.fill(bytesPerSlot);
    capacity[0] = 0;
    int cursor = 1;
    for (const auto& [seq, info] : old)
    {
        unsigned left = info.bytes;
        while (left > 0 && cursor < static_cast<int>(capacity.size()) &&
               start + cursor <= info.lastSubmit)
        {
            const unsigned served = std::min(left, capacity.at(cursor));
            left -= served;
            capacity.at(cursor) -= served;
            if (capacity.at(cursor) == 0)
            {
                ++cursor;
            }
        }
        if (left > 0)
        {
            return drop;
        }
    }
    unsigned arrivalsTotal = 0;
    for (unsigned packets : arrivals)
    {
        arrivalsTotal += packets;
    }
    const unsigned budget = std::min(maxDeclines, arrivalsTotal / 20);
    if (policy == "early" || policy == "burst")
    {
        unsigned remaining = budget;
        std::array<unsigned, count> order{};
        for (unsigned i = 0; i < order.size(); ++i)
        {
            order[i] = i;
        }
        if (policy == "burst")
        {
            std::stable_sort(order.begin(), order.end(),
                             [&arrivals](auto a, auto b) { return arrivals[a] > arrivals[b]; });
        }
        for (unsigned i : order)
        {
            drop[i] = std::min(remaining, arrivals[i]);
            remaining -= drop[i];
        }
        return drop;
    }

    // An arc u->v bounds the number of whole, admitted SDUs in buckets [u,v).
    // Include upper/lower adjacent arrival constraints and all interval service constraints.
    std::array<unsigned, count + horizon + 1> prefix{};
    for (unsigned k = 0; k < capacity.size(); ++k)
    {
        prefix[k + 1] = prefix[k] + capacity[k];
    }
    constexpr auto inf = std::numeric_limits<unsigned>::max();
    std::array<unsigned, count + 1> accepted{};
    accepted.fill(inf);
    accepted[0] = 0;
    for (unsigned step = 0; step <= count; ++step)
    {
        bool changed = false;
        for (unsigned first = 0; first < count; ++first)
        {
            if (accepted[first + 1] < accepted[first])
            {
                accepted[first] = accepted[first + 1];
                changed = true;
            }
            if (accepted[first] == inf)
            {
                continue;
            }
            for (unsigned last = first; last < count; ++last)
            {
                unsigned limit = (prefix[last + horizons[last] + 1] - prefix[first + 1]) / unit;
                if (first == last)
                {
                    limit = std::min(limit, arrivals[first]);
                }
                if (accepted[first] + limit < accepted[last + 1])
                {
                    accepted[last + 1] = accepted[first] + limit;
                    changed = true;
                }
            }
        }
        if (!changed)
        {
            break;
        }
    }
    if (accepted.back() > arrivalsTotal || arrivalsTotal - accepted.back() > budget)
    {
        return drop;
    }
    for (unsigned i = 0; i < count; ++i)
    {
        drop[i] = arrivals[i] - (accepted[i + 1] - accepted[i]);
    }
    return drop;
}
