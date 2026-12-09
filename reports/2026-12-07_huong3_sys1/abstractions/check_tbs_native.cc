#include "ns3/lte-amc.h"
#include "ns3/object.h"

#include <iostream>

int
main()
{
    auto amc = ns3::CreateObject<ns3::LteAmc>();
    constexpr int packetBudgetBytes = 532;

    for (int prbs : {2, 4, 8, 12, 24})
    {
        int minimumMcs = -1;
        int bytesAtMinimum = -1;
        for (int mcs = 0; mcs <= 28; ++mcs)
        {
            int bytes = amc->GetDlTbSizeFromMcs(mcs, prbs) / 8;
            if (bytes >= packetBudgetBytes)
            {
                minimumMcs = mcs;
                bytesAtMinimum = bytes;
                break;
            }
        }
        std::cout << prbs << ' ' << minimumMcs << ' ' << bytesAtMinimum << ' '
                  << amc->GetDlTbSizeFromMcs(0, prbs) / 8 << '\n';
    }
}
