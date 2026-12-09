#include "controller.h"

#include <iostream>
#include <stdexcept>
#include <string>

int main(int argc, char** argv)
{
    using namespace cutover;
    if (argc != 13)
    {
        return 2;
    }
    try
    {
        const std::string_view policy = argv[1];
        const unsigned slot = std::stoul(argv[2]);
        const unsigned limit = std::stoul(argv[3]);
        const unsigned qBytes = std::stoul(argv[4]);
        const unsigned service = std::stoul(argv[5]);
        const unsigned threshold = std::stoul(argv[6]);
        if (slot < REQUEST || limit > 8 || slot > REQUEST + limit || qBytes > 1'000'000 ||
            service > 10'000 || threshold > 1'000'000 ||
            (policy != "always" && policy != "fixed" && policy != "queue" && policy != "predict"))
        {
            return 2;
        }
        std::array<unsigned, HORIZON> arriving{};
        for (unsigned k = 0; k < LOOKAHEAD; ++k)
        {
            arriving.at(slot-START+k) = std::stoul(argv[7+k]);
            if (arriving.at(slot-START+k) > 1000)
            {
                return 2;
            }
        }
        std::cout << static_cast<unsigned>(Choose(policy, slot, limit, qBytes, service, threshold, arriving))
                  << '\n';
    }
    catch (const std::exception&)
    {
        return 2;
    }
}
