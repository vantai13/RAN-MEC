"""Trace score and pre-cutover decision policies for the SYS5 opportunity screen."""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from math import comb
from pathlib import Path
from statistics import median

ROOT=Path(__file__).resolve().parent
MS=1_000_000
DECIDE=336
DEADLINE=12*MS
ACTIONS=(336,340,344)
POLICIES=('static','context_fixed','edge','ran','additive','joint')


def score(folder):
    manifest=folder/'manifest.json'
    raw=manifest.read_bytes()
    assert sha256(raw).hexdigest()==(folder/'manifest.sha256').read_text().split()[0]
    rows=[]
    for item in json.loads(raw):
        path=folder/item['path']
        raw=path.read_bytes()
        assert sha256(raw).hexdigest()==item['sha256'],path
        rows.append(score_trace(item,raw.decode(),path))
    return rows


def score_trace(item,raw,path):
    data=defaultdict(dict)
    resource=Counter()
    used=Counter()
    radio_service=Counter()
    edge_state={}
    observe=None
    switch=None
    prefix=[]
    for event in csv.DictReader(raw.splitlines()):
        k=event['kind']
        t,i,s,u,b=(int(event[key]) for key in ('t_ns','seq','site','rnti','bytes'))
        if k in ('app','cpu_start','cpu_done','tx','ing','reassemble','rx','shutdown_drop','bg_tx','bg_rx'):
            assert i not in data[k],(path,k,i)
            data[k][i]=(t,s,b)
        if k=='edge_state':
            assert t==DECIDE*MS
            edge_state[s]=(u,b)
        elif k=='observe' and t<DECIDE*MS+MS:
            assert t==DECIDE*MS+100
            observe=i
        elif k=='switch':
            switch=i
        elif k in ('prb_new','prb_retx'):
            physical=t//MS
            resource[physical]+=b
            used[s]+=b
        elif k=='dci_new' and s==0 and (DECIDE-12)*MS<=t<DECIDE*MS:
            radio_service[t//MS]+=b
        if t<DECIDE*MS and k not in ('loan',):
            prefix.append((k,t,i,s,u,b))
    app,cpu_start,cpu_done,tx,ing,rec,rx,drop,bg,bg_rec=(data[k] for k in
        ('app','cpu_start','cpu_done','tx','ing','reassemble','rx','shutdown_drop','bg_tx','bg_rx'))
    assert max(resource.values())<=50,path
    assert set(app)==set(cpu_start)==set(cpu_done)==(set(tx)|set(drop)) and not set(tx)&set(drop),path
    assert set(rec)==set(rx),path
    cut=item['cutover']
    assert switch==cut and set(edge_state)=={0,1} and (observe is not None)==(cut is not None),path
    for i,(t,s,duration) in app.items():
        assert s==int(cut is not None and t>=cut*MS),path
        assert t<=cpu_start[i][0] and cpu_done[i][0]-cpu_start[i][0]==duration*1000,path
        if i in drop:
            assert s==0 and drop[i][0]>=356*MS,path
        else:
            assert (tx[i][0]>=cpu_done[i][0]) and (s==1 or cut is None or tx[i][0]<356*MS),path
        if i in rec:
            assert i in tx and i in ing and tx[i][0]<=ing[i][0]<=rec[i][0]<=rx[i][0],path
    cohort=[i for i,(t,_,_) in app.items() if 320*MS<=t<368*MS]
    late={i for i,(t,_,_) in app.items() if i not in rec or rec[i][0]-t>DEADLINE}
    rival=[i for i,(t,_,_) in bg.items() if 320*MS<=t<388*MS and
           (i not in bg_rec or bg_rec[i][0]-t>DEADLINE)]
    born=Counter(t//MS for t,_,_ in app.values() if (DECIDE-8)*MS<=t<DECIDE*MS)
    prefix_hash=sha256(repr(prefix).encode()).hexdigest()
    release_hash=sha256(repr([(i,v[0]) for i,v in sorted(app.items())]).encode()).hexdigest()
    return dict(item,offer=len(cohort),late=sorted(late.intersection(cohort)),
                old=sorted(i for i in late if app[i][0]<DECIDE*MS),rival=sorted(rival),
                new=sorted(i for i in late.intersection(cohort) if app[i][0]>=DECIDE*MS),
                drop=sorted(drop),shutdown_drained=not drop if cut else None,switched=cut is not None,
                a_drain_last=max((t for t,s,_ in tx.values() if s==0),default=0),
                a_post_deadline=sum(t>=344*MS and s==0 for t,s,_ in app.values()),
                cpu_used_us=sum(v[2] for v in app.values()),prb_target=used[0],prb_rival=used[1],
                edge=edge_state,queue=observe,service=sum(radio_service.values())/12,
                rate_est=sum(born.values())/8,
                prefix_hash=prefix_hash,release_hash=release_hash,
                competitor_sig=sha256(repr(sorted(bg.items())).encode()).hexdigest())


def ready(rows):
    result=defaultdict(dict)
    for r in rows:
        assert r['arm'] not in result[r['id']]
        result[r['id']][r['arm']]=r
    for case,arms in result.items():
        assert set(arms)=={'inc0','inc4','inc8','loan0','loan4','loan8','stay'}
        keep=arms['inc0']
        for r in arms.values():
            for k in ('profile','channel','run','cpu','wire','prop','prefix_hash','release_hash',
                      'competitor_sig','offer','edge','service','rate_est'):
                assert r[k]==keep[k],(case,k,r['arm'])
            if r['arm']!='stay':
                assert r['queue']==keep['queue'] and r['a_post_deadline']==0
                assert r['switched'] and r['a_drain_last']<356*MS
            else:
                assert not r['switched'] and r['a_post_deadline']>0
    return result


def passes(r):
    return 20*len(r['late'])<=r['offer']


def objective(r):
    return (not passes(r),len(r['late']),len(r['drop']),r['cutover'])


def forecast(case, cutover, edge, queue, service, additive=False):
    # Offered rate and all state are observed by the decision epoch. No future
    # releases, fading, background work, outcomes or candidate traces enter.
    rate=max(1,round(case['rate_est']))
    service=max(530,service)
    available_cpu=[e[0]/MS for e in edge]
    available_wire=[e[1]/MS for e in edge]
    ready=[]
    for slot in range(16):
        site=int(slot+DECIDE>=cutover)
        for _ in range(rate):
            release=slot+0.22
            available_cpu[site]=max(available_cpu[site],release)+case['cpu'][site]/1000
            available_wire[site]=max(available_wire[site],available_cpu[site])+case['wire'][site]/1000
            ready.append((available_wire[site]+case['prop'][site]/1000,release))
    radio=queue/service
    lateness=[]
    latency=[]
    for arrival,release in sorted(ready):
        if additive:
            completion=arrival+radio+3.0+530/service
        else:
            radio=max(radio,arrival)+530/service
            completion=radio+3.0
        latency.append(completion-release)
        lateness.append(max(0.,completion-release-12))
    return sum(x>0 for x in lateness),sum(lateness),sum(latency),cutover


def calibration(cases, radio):
    rows=[arms[radio+'0'] for arms in cases.values()]
    stock=min(ACTIONS,key=lambda c:(
        -sum(passes(a[f'{radio}{c-DECIDE}']) for a in cases.values()),
        sum(len(a[f'{radio}{c-DECIDE}']['late']) for a in cases.values()),c))
    background_radio={}
    prior={}
    context_fixed={}
    for r in rows:
        k=r['profile'],r['channel']
        sub=[u for u in rows if (u['profile'],u['channel'])==k]
        context_fixed[k]=min(ACTIONS,key=lambda c:(
            -sum(passes(cases[u['id']][f'{radio}{c-DECIDE}']) for u in sub),
            sum(len(cases[u['id']][f'{radio}{c-DECIDE}']['late']) for u in sub),c))
        background_radio[k]=(median(u['queue'] for u in sub),median(u['service'] for u in sub))
        prior[k]=[(median(u['edge'][s][0] for u in sub),median(u['edge'][s][1] for u in sub)) for s in (0,1)]
    return stock,context_fixed,background_radio,prior


def decisions(cases,radio,cal):
    selected=[]
    static,context_fixed,background_radio,prior=cal
    for number,arms in sorted(cases.items()):
        candidates={a:arms[f'{radio}{a-DECIDE}'] for a in ACTIONS}
        case=candidates[DECIDE]
        key=case['profile'],case['channel']
        edge=[case['edge'][0],case['edge'][1]]
        actual=(case['queue'],case['service'])
        spec={'edge':(edge,background_radio[key],False),'ran':(prior[key],actual,False),
              'joint':(edge,actual,False),'additive':(edge,background_radio[key],True)}
        policies={p:min(ACTIONS,key=lambda a:forecast(case,a,e,q,v,ad)) for p,(e,(q,v),ad) in spec.items()}
        policies['static']=static
        policies['context_fixed']=context_fixed[key]
        policies['oracle']=min(ACTIONS,key=lambda a:objective(candidates[a]))
        selected.append(dict(id=number,profile=case['profile'],channel=case['channel'],
                             arms={p:candidates[a]['arm'] for p,a in policies.items()}))
    return selected


def summary(cases,pairs,base):
    data={}
    n=len(pairs)
    for key in (*POLICIES,'oracle'):
        wins,losses=0,0
        misses,passed,old,rival,drops,viol=0,0,0,0,0,0
        cpu,prb,prb_rival,deferral=0,0,0,0
        choices=Counter()
        for pair in pairs:
            r=cases[pair['id']][pair['arms'][key]]
            ref=cases[pair['id']][pair['arms'][base]]
            good,ref_good=passes(r),passes(ref)
            wins+=good and not ref_good
            losses+=ref_good and not good
            misses+=len(r['late'])
            passed+=good
            old+=len(set(r['old'])-set(ref['old']))
            rival+=len(set(r['rival'])-set(ref['rival']))
            drops+=len(r['drop'])
            viol+=bool(r['drop'])
            cpu+=r['cpu_used_us']
            prb+=r['prb_target']
            prb_rival+=r['prb_rival']
            deferral+=r['cutover']-DECIDE
            choices[r['cutover']]+=1
        exact=sum(comb(wins+losses,j) for j in range(wins,wins+losses+1))/2**(wins+losses)
        data[key]=dict(n=n,compliant=passed,misses=misses,wins=wins,losses=losses,
                       pp=100*(wins-losses)/n,p=exact,old_harm=old,rival_harm=rival,
                       shutdown_drops=drops,shutdown_cases=viol,compute_service_us=cpu,
                       grant_target_prb_slots=prb,grant_rival_prb_slots=prb_rival,
                       mean_deferral_ms=deferral/n,choices=dict(choices))
    return data


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('panel',choices=('pilot','dev','eval'))
    a=p.parse_args()
    folder=ROOT/a.panel
    rows=score(folder)
    data=ready(rows)
    (folder/'candidate_outcomes.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
    print(f'{a.panel} validated all {len(rows)} trajectories / {len(data)} paired cases',flush=True)
    if a.panel=='pilot':
        return
    if a.panel=='dev':
        training=data
    else:
        rows_dev=json.loads((ROOT/'dev/candidate_outcomes.json').read_text())
        for row in rows_dev:
            row['edge']={int(k):v for k,v in row['edge'].items()}
        training=ready(rows_dev)
    out={}
    for radio in ('inc','loan'):
        cal=calibration(training,radio)
        train_dec=decisions(training,radio,cal)
        train_metrics=summary(training,[x for x in train_dec if x['profile']!=0],'static')
        rank=lambda k:(-train_metrics[k]['compliant'],train_metrics[k]['misses'],POLICIES.index(k))
        strong=min(POLICIES,key=rank)
        local=min(('static','context_fixed','edge','ran','additive'),key=rank)
        pairs=decisions(data,radio,cal)
        hetero=[x for x in pairs if x['profile']!=0]
        groups={str(profile):summary(data,[x for x in pairs if x['profile']==profile],strong)
                for profile in range(4)}
        out[radio]=dict(strong=strong,local=local,profiles=groups,hetero=summary(data,hetero,strong),
                        vs_local=summary(data,hetero,local),pairs=pairs,train_metrics=train_metrics)
        for pol,s in out[radio]['hetero'].items():
            print(radio,strong,pol,s['n'],s['compliant'],s['misses'],s['wins'],s['losses'],
                  round(s['pp'],3),round(s['p'],6),s['old_harm'],s['rival_harm'],s['shutdown_cases'])
    (folder/'decisions.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
