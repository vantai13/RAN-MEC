#include "ns3/lte-amc.h"
#include <iostream>

int main()
{
    auto amc=ns3::CreateObject<ns3::LteAmc>();
    for (unsigned prb : {24U,25U})
    {
        std::cout << prb << ',' << amc->GetDlTbSizeFromMcs(28,prb)/8 << '\n';
    }
}
