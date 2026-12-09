"""Log TBLER without changing behavior for the known competitor-harm witness."""
from pathlib import Path
import json
import os
import re

from fit2_study import capture

ROOT=Path(__file__).resolve().parent
PANEL='truth_epa'
ID=107
manifest=json.loads((ROOT/PANEL/'manifest.json').read_text())
arms=('radio3_now','queue_g3_b44_t324_fit','queue_g3_b44_t332_fit')
out=ROOT/'phy_witness'
out.mkdir()
os.environ['NS_LOG']='LteSpectrumPhy=level_debug|prefix_time'
pattern=re.compile(r'^\+(\d+\.\d+)s .*RNTI 2 size (\d+) mcs (\d+) bitmap (\d+) layer 0 TBLER (\S+) corrupted (\w+)')
data={}
for arm in arms:
    case=next(r for r in manifest if r['id']==ID and r['arm']==arm)
    row=capture(case,arm,out,case['control_delay'])
    assert row['sha256']==case['sha256']
    samples=[]
    for line in (out/row['path']).with_suffix('.stderr').open():
        m=pattern.search(line)
        if not m:
            continue
        t,size,mcs,prb,bler,failed=m.groups()
        when=round(float(t)*1e9)
        if 330_000_000<=when<354_000_000:
            samples.append([when,int(size),int(mcs),int(prb),float(bler),failed=='true'])
    assert samples
    data[arm]=dict(byte_matched=True,samples=samples)
print(json.dumps(data,indent=2))
