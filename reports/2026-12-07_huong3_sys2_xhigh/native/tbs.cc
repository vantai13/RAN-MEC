#include "ns3/lte-amc.h"
#include <iostream>
int main()
{
    const auto amc = ns3::CreateObject<ns3::LteAmc>();
    for (uint8_t cqi = 8; cqi <= 15; ++cqi)
    {
        const auto mcs = amc->GetMcsFromCqi(cqi);
        std::cout << +cqi << ',' << +mcs << ',' << amc->GetDlTbSizeFromMcs(mcs, 24) / 8 << '\n';
    }
}
