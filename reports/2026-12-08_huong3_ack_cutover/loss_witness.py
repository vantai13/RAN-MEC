"""Re-score discordant episodes and retain matched late packet IDs and times."""
import csv
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def events(path):
    offered={}
    end={}
    for r in csv.DictReader(path.open()):
        t,seq=int(r['t_ns']),int(r['seq'])
        if r['kind'] in ('tx','decline') and 320000000<=t<368000000:
            offered[seq]=t
        elif r['kind']=='reassemble':
            end[seq]=t
    late={i for i,t in offered.items() if end.get(i,float('inf'))>t+12000000}
    return offered,end,late


def run(name):
    folder=ROOT/name
    by={(r['id'],r['arm']):r for l in (folder/'scored.jsonl').open() for r in [json.loads(l)]}
    out=[]
    for (i,arm),r in by.items():
        if arm!='ack1000_g4_r16':
            continue
        base=by[i,'radio3_now']
        if base['compliant']==r['compliant']:
            continue
        release,b,l0=events(folder/base['path'])
        release2,c,l1=events(folder/r['path'])
        assert release==release2
        format_=lambda ids: [{'id':j,'release_ns':release[j],'incumbent_rx_ns':b.get(j),
                             'candidate_rx_ns':c.get(j)} for j in sorted(ids)]
        out.append(dict(id=i,run=r['run'],distance=r['distance'],rate=r['rate'],prefill=r['prefill'],
                        background=r['background'],total=len(release),allowed=len(release)//20,
                        incumbent_misses=len(l0),candidate_misses=len(l1),
                        recover=format_(l0-l1),new_late=format_(l1-l0),first_loan=r['first_loan']))
    return out


if __name__=='__main__':
    print(json.dumps({p:run(p) for p in ('truth_epa','truth_eva')},indent=2))
