#include "controller.h"
#include <cassert>

int main()
{
    using namespace cutover;
    std::array<unsigned, HORIZON> arrivals{};
    assert(Choose("always", REQUEST, 8, 10000, 0, 0, arrivals) == Event::Commit);
    assert(Choose("fixed", REQUEST, 2, 0, 0, 0, arrivals) == Event::Wait);
    assert(Choose("fixed", REQUEST + 2, 2, 0, 0, 0, arrivals) == Event::Commit);
    assert(Choose("queue", REQUEST, 8, 2100, 0, 2120, arrivals) == Event::Commit);
    assert(Choose("queue", REQUEST+8, 8, 2200, 0, 2120, arrivals) == Event::Forced);
    assert(Choose("predict", REQUEST, 8, 1000, 0, 1000, arrivals) == Event::Wait);
    assert(Choose("predict", REQUEST, 8, 1000, 1000, 1000, arrivals) == Event::Commit);
    arrivals.fill(7);
    assert(PredictedBacklog(REQUEST, 0, arrivals, 1000) == 6*(7*530-1000));
    assert(Choose("predict", REQUEST, 8, 0, 1000, 1000, arrivals) == Event::Wait);
    assert(Choose("predict", REQUEST+8, 8, 0, 1000, 1000, arrivals) == Event::Forced);
}
