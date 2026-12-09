"""Optimistic tail-only rescue estimate for the cap pilot's stock traces."""
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
MODEL=ROOT.parents[1]/'2026-12-07_huong3_sys2'/'audit'
sys.path.insert(0,str(MODEL))
from native_packets import event_replay

MS=1_000_000
rows=json.loads((ROOT/'pilot/manifest.json').read_text())
out=[]
for row in rows:
    if row['arm']!='stock' or row['rate']==1:
        continue
    t_ing,t_tx,t_rx,*_=event_replay(ROOT/row['path'],row['sha256'])
    arrivals={i:t for i,(t,_) in t_ing.items() if 320*MS<=t<368*MS}
    actual=sum(t_rx.get(i,float('inf'))>t+12*MS for i,t in arrivals.items())
    optimistic=sum(min(t_rx.get(i,float('inf')),t_tx.get(i,float('inf'))+3*MS)>t+12*MS
                   for i,t in arrivals.items())
    assert optimistic <= actual
    out.append({'id':row['id'],'rate':row['rate'],'distance':row['distance'],'n':len(arrivals),
                'actual_late':actual,'optimistic_late':optimistic,
                'actual_compliant':20*actual<=len(arrivals),
                'optimistic_compliant':20*optimistic<=len(arrivals),
                'rescue':20*optimistic<=len(arrivals)<20*actual})
print(json.dumps({'episodes':len(out),'rescues':sum(r['rescue'] for r in out),'cases':out},indent=2))
