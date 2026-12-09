#pragma once

#include <array>
#include <cstdint>
#include <string_view>

namespace cutover
{
constexpr unsigned REQUEST = 336;
constexpr unsigned START = 320;
constexpr unsigned HORIZON = 48;
constexpr unsigned PACKET_BYTES = 530;
constexpr unsigned LOOKAHEAD = 6;

enum class Event : unsigned { Wait, Commit, Forced };

inline unsigned
PredictedBacklog(unsigned time,
                 unsigned queued,
                 const std::array<unsigned, HORIZON>& offered,
                 unsigned slotBytes)
{
    for (unsigned k = 0; k < LOOKAHEAD; ++k)
    {
        queued += offered.at(time - START + k) * PACKET_BYTES;
        queued = queued > slotBytes ? queued - slotBytes : 0;
    }
    return queued;
}

inline Event
Choose(std::string_view policy,
       unsigned time,
       unsigned limit,
       unsigned queueBytes,
       unsigned expectedService,
       unsigned threshold,
       const std::array<unsigned, HORIZON>& offered)
{
    bool ready = false;
    if (policy == "always" || (policy == "fixed" && time >= REQUEST + limit))
    {
        ready = true;
    }
    else if (policy == "queue")
    {
        ready = queueBytes <= threshold;
    }
    else if (policy == "predict")
    {
        // Require current queue to fit in two more opportunities, and also
        // require headroom after draining the six planned arrival batches.
        ready = expectedService > 0 && queueBytes <= 2 * expectedService &&
                PredictedBacklog(time, queueBytes, offered, expectedService) <= threshold;
    }
    if (ready)
    {
        return Event::Commit;
    }
    return time >= REQUEST + limit ? Event::Forced : Event::Wait;
}
} // namespace cutover
