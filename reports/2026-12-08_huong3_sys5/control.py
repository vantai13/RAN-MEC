"""Reduction to SYS4's stock bearer path with no upstream work or queued shaping."""
import csv
from io import StringIO
import os
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parent
args=['--shared=1','--bandwidth=50','--sharedSpare=1','--admission=none',
      '--tap=1','--route=fixed','--waitLimit=4','--prefill=2','--distance=360','--run=1094000',
      '--phyErrors=1','--harq=1','--rate=4','--background=1','--rngSeed=742234',
      '--fading=/home/vantai/research/simulators/ns-3-dev/src/lte/model/fading-traces/fading_trace_EPA_3kmph.fad']
env=os.environ|{'LD_PRELOAD':str(ROOT/'native/partial.so')}
radio=('tx','rx','ing','reassemble','piece','pdu','prb_new','prb_retx',
       'dci_new','dci_retx','switch','bg_tx','bg_rx')
old=subprocess.check_output([str(ROOT.parent/'2026-12-08_huong3_sys4/native/native'),*args],env=env,text=True)
new=subprocess.check_output([str(ROOT/'native/native'),*args,'--sys5=1','--edgeProfile=4'],env=env,text=True)
old_rows=list(csv.DictReader(StringIO(old)))
new_rows=list(csv.DictReader(StringIO(new)))
for label in radio:
    a=[r for r in old_rows if r['kind']==label]
    b=[r for r in new_rows if r['kind']==label]
    assert a==b,(label,len(a),len(b))
    print(label,len(a),'exact')
app={r['seq']:r['t_ns'] for r in new_rows if r['kind']=='app'}
tx={r['seq']:r['t_ns'] for r in new_rows if r['kind']=='tx'}
assert app==tx
print('Zero-work SYS5 app-clock = SYS4 tx clock',len(app),'requests')
