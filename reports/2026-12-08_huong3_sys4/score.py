"""Independent raw CSV rescore and timing ledger for v07 and SYS4."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import median

MS = 1_000_000
SLA = 12*MS
SWITCH = 336*MS
ROOT = Path(__file__).resolve().parent


def score(r, folder):
    path = folder/r['path']
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==r['sha256'], path
    tx,rx,bg,bg_rx,plan={},{},{},{},{}
    events=defaultdict(list)
    fragments=defaultdict(list)
    grants=Counter()
    for x in csv.DictReader(raw.decode().splitlines()):
        k=x['kind']
        t,i,site,_,b=map(int,(x[j] for j in ('t_ns','seq','site','rnti','bytes')))
        if k in ('tx','decline'):
            assert i not in tx
            tx[i]=(t,k=='decline',site)
        elif k=='reassemble':
            assert i not in rx
            rx[i]=t
        elif k=='bg_tx':
            bg[i]=t
        elif k=='bg_rx':
            bg_rx[i]=t
        elif k=='piece':
            fragments[i].append((t,b))
        elif k=='plan':
            plan[i]=b
        elif k in ('request','retired','retired_rx','scan','applied','loan','gate'):
            events[k].append((t,i,site,b))
        elif k in ('prb_new','prb_retx'):
            grants[str(site),t//MS]+=b
    assert all(sum(grants[str(site),t] for site in (0,1,2))<=50 for _,t in grants)
    cohort=[i for i,(t,_,_) in tx.items() if 320*MS<=t<368*MS]
    assert sum(plan.values())==len(cohort)
    declines={i for i in cohort if tx[i][1]}
    assert declines.isdisjoint(rx)
    late={i for i in cohort if rx.get(i,math.inf)>tx[i][0]+SLA}
    old={i for i,(t,_,_) in tx.items() if t<SWITCH and rx.get(i,math.inf)>t+SLA}
    competitor={i for i,t in bg.items() if 320*MS<=t<388*MS and bg_rx.get(i,math.inf)>t+SLA}
    settled=max((min(t+SLA,rx.get(i,math.inf)) for i,(t,refused,_) in tx.items()
                 if t<SWITCH and not refused),default=0)
    expiry=max((t+SLA for t,refused,_ in tx.values() if t<SWITCH and not refused),default=0)
    requests=[t for t,_,on,_ in events['loan'] if on]
    applied=[(t,groups,prbs) for t,groups,site,prbs in events['applied'] if site==0]
    if events['request']:
        assert all(t>=settled for t,_,_,_ in events['retired'])
        assert all(t>=settled for t,_,_ in applied),path
    early_slots={t//MS for t,_,_ in applied if t<348*MS}
    overlap_ids=sorted(i for i in cohort if any(t//MS in early_slots for t,_ in fragments[i]))
    if applied:
        assert Counter((t,g) for t,g,_ in applied)==Counter(
            (t,g) for t,g,site,_ in events['applied'] if site==1),path
        enabled_slots={slot for _,slot,on,_ in events['loan'] if on}
        assert all(t//MS in enabled_slots for t,_,_ in applied),path
    critical=defaultdict(list)
    critical3=defaultdict(list)
    # The setup serializes each original 530-byte SDU over RLC; count only
    # not-yet-submitted bytes before the slot on the expiry arm.
    if r['arm'] in ('expiry','expiry_g4'):
        for tti in range(336,348):
            t=tti*MS
            for i in late-declines:
                release=tx[i][0]
                if release<=t<=release+SLA and sum(b for at,b in fragments[i] if at<t)<530:
                    critical[tti].append(i)
                    if t <= release+SLA-3*MS:
                        critical3[tti].append(i)
    return dict(id=r['id'],arm=r['arm'],channel=r['channel'],run=r['run'],
                prefill=r['prefill'],rate=r['rate'],distance=r['distance'],background=r['background'],
                older=r.get('older',0),shift=r.get('shift',0),volume=r.get('volume',32),
                offered=len(cohort),success=20*len(late)<=len(cohort),late=sorted(late),
                old=sorted(old),competitor=sorted(competitor),declines=sorted(declines),
                release_sig=hashlib.sha256(repr([(i,tx[i]) for i in sorted(tx)]).encode()).hexdigest(),
                bg_sig=hashlib.sha256(repr(sorted(bg.items())).encode()).hexdigest(),
                settled=settled,expiry=expiry,
                switch=next((int(x['t_ns']) for x in csv.DictReader(raw.decode().splitlines()) if x['kind']=='switch'),None),
                burst_last=max(k for k,v in plan.items() if v>r['rate']),
                reply=next((t for t,_,_,_ in events['retired_rx']),None),
                request=min(requests,default=None),first_applied=min((t for t,_,_ in applied),default=None),
                overlap_ids=overlap_ids,applied=applied,prb_slots=sum(3*g for _,g,_ in applied),
                total_target_prbs=sum(x for (s,_),x in grants.items() if s=='0'),
                total_competing_prbs=sum(x for (s,_),x in grants.items() if s=='1'),
                control_bytes=sum(b for k in ('request','retired') for _,_,_,b in events[k]),
                gate=any(i for _,i,_,_ in events['gate']),
                scans=len(events['scan']),examined=sum(i for _,i,_,_ in events['scan']),
                elapsed_ns=sum(b for _,_,_,b in events['scan']),
                critical=critical,critical3=critical3)


def run(folders,legacy):
    for name in folders:
        folder=Path(name)
        if not folder.is_absolute():
            folder=ROOT/folder
        manifest=folder/'manifest.json'
        expected=(folder/'manifest.sha256').read_text().split()[0]
        assert hashlib.sha256(manifest.read_bytes()).hexdigest()==expected
        rows=[score(r,folder) for r in json.loads(manifest.read_text())]
        output=ROOT/(folder.name+('_v07_rescore' if legacy else '_metrics')+'.json')
        output.write_text(json.dumps(rows,separators=(',',':'))+'\n')
        if legacy:
            published={k:(n,l) for k,n,l in (
                [('radio3_now',87,11253),('expiry_g4',86,10719),('ack1000_g4_r16',86,10715)]
                if folder.name=='truth_epa' else
                [('radio3_now',72,12145),('expiry_g4',73,11259),('ack1000_g4_r16',73,11254)])}
            for a,(n,l) in published.items():
                selected=[r for r in rows if r['arm']==a]
                assert (sum(r['success'] for r in selected),sum(len(r['late']) for r in selected))==(n,l)
            baseline={r['id']:r for r in rows if r['arm']=='expiry_g4'}
            assert all(r['success']==baseline[r['id']]['success'] and
                       r['old']==baseline[r['id']]['old'] and r['competitor']==baseline[r['id']]['competitor']
                       for r in rows if r['arm']=='ack1000_g4_r16')
        print(folder.name,len(rows),output.name)


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('--legacy',action='store_true')
    p.add_argument('folders',nargs='+')
    a=p.parse_args()
    run(a.folders,a.legacy)
