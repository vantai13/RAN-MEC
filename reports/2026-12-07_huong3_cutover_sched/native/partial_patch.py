"""Apply the Type-0 partial-RBG correction to local ns-3 source copies."""
from pathlib import Path
root=Path(__file__).resolve().parent
scheduler=root/'rr-ff-mac-scheduler.cc'
s=scheduler.read_text()
s=s.replace('namespace ns3\n{','''
namespace
{
std::set<const ns3::FfMacScheduler*> partialScheduler;
}
extern "C" void
CutoverEnablePartialRbg(const ns3::FfMacScheduler* scheduler)
{
    partialScheduler.insert(scheduler);
}
namespace ns3
{''',1)
s=s.replace('int rbgNum = m_cschedCellConfig.m_dlBandwidth / rbgSize;',
'''const bool partial = partialScheduler.contains(this);
    const int bandwidth = m_cschedCellConfig.m_dlBandwidth;
    int rbgNum = (bandwidth + (partial ? rbgSize - 1 : 0)) / rbgSize;''',1)
s=s.replace('rbgMap.resize(m_cschedCellConfig.m_dlBandwidth / rbgSize, false);',
            'rbgMap.resize(rbgNum, false);',1)
begin=s.index('        uint32_t rbgMask = 0;\n        uint16_t i = 0;',s.index('        int tbSize ='))
end=s.index('\n\n        for (std::size_t i = 0; i < nLayer; i++)',begin)
s=s[:begin]+s[end:]
tb='        int tbSize = (m_amc->GetDlTbSizeFromMcs(newDci.m_mcs.at(0), rbgPerTb * rbgSize) / 8);'
assert s.count(tb)==1
s=s.replace(tb,'''        // Resolve the actual PRB count from the final mask before sizing the TB.
        uint16_t allocatedGroups = 0;
        int allocatedPrbs = 0;
        while (allocatedGroups < rbgPerTb)
        {
            if (!rbgMap.at(rbgAllocated))
            {
                newDci.m_rbBitmap |= (uint32_t{1} << rbgAllocated);
                rbgMap.at(rbgAllocated) = true;
                ++rbgAllocatedNum;
                ++allocatedGroups;
                allocatedPrbs += std::min(rbgSize, bandwidth - rbgAllocated * rbgSize);
            }
            ++rbgAllocated;
        }
        const int tbSize = m_amc->GetDlTbSizeFromMcs(newDci.m_mcs.at(0), allocatedPrbs) / 8;''')
scheduler.write_text(s)

for name in ('lte-enb-phy.cc','lte-ue-phy.cc'):
    p=root/name
    s=p.read_text()
    expr='for (int k = 0; k < GetRbgSize(); k++)'
    assert s.count(expr)==1,name
    s=s.replace(expr,'for (int k = 0; k < GetRbgSize() && i * GetRbgSize() + k < m_dlBandwidth; k++)')
    p.write_text(s)
