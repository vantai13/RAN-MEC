"""Matched SYS4 comparisons at the same workload and borrower policy."""
import argparse
from collections import defaultdict
import json
from math import comb
from pathlib import Path
from statistics import median

MS = 1_000_000
ROOT=Path(__file__).resolve().parent


def med(values):
    return median(values) if values else None


def group(rows, labels):
    d=defaultdict(list)
    for r in rows:
        d[tuple(r[k] for k in labels)].append(r)
    return d


def score(rows, verbose=False, comparator="expiry"):
    lookup={(r['id'],r['arm']):r for r in rows}
    assert len(lookup)==len(rows)
    overall={}
    for (arm,),trajectories in group(rows,('arm',)).items():
        compared=[(r,lookup[r['id'],comparator]) for r in trajectories]
        observed=[]
        for r,b in compared:
            assert r['offered']==b['offered'] and r['release_sig']==b['release_sig']
            assert r['declines']==b['declines'] and r['bg_sig']==b['bg_sig']
            assert r['gate']==b['gate']
            if not r['arm'].startswith('mac'):
                assert r['settled']==b['settled']
            if r['arm'].startswith('rtt') or r['arm'] in ('ideal','lost'):
                assert not r['applied'] or r['applied'][0][0]>=r['settled']
            reference=lookup[r['id'],'incumbent']
            win=r['success'] and not b['success']; loss=b['success'] and not r['success']
            early=[(t,g,z) for t,g,z in r['applied'] if t<348*MS]
            useful={i for t,_,_ in early for i in b['critical'].get(str(t//MS),[])}
            slack={i for t,_,_ in early for i in b['critical3'].get(str(t//MS),[])}
            delta=dict(id=r['id'],channel=r['channel'],earlier=bool(early),
                       critical_overlap=bool(useful),critical_witnesses=len(useful),
                       critical3_overlap=bool(slack),critical3_witnesses=len(slack),
                       overlap_recovered=len(useful-set(r['late'])),
                       overlap_submitted_recovered=len((useful-set(r['late'])) & set(r['overlap_ids'])),
                       win=win,loss=loss,miss_difference=len(r['late'])-len(b['late']),
                       competing_difference=len(r['competitor'])-len(b['competitor']),
                       old_late_new=len(set(r['old'])-set(reference['old'])),
                       competing_late_new=len(set(r['competitor'])-set(reference['competitor'])),
                       old_late_recovered=len(set(reference['old'])-set(r['old'])),
                       competing_late_recovered=len(set(reference['competitor'])-set(r['competitor'])),
                       gate=r['gate'],early_prb=sum(3*g for _,g,_ in early),
                       prb_slots=r['prb_slots'],control_bytes=r['control_bytes'],scans=r['scans'],
                       examined=r['examined'],elapsed_ns=r['elapsed_ns'],
                       first_request=r['request'],reply=r['reply'],first_applied=r['first_applied'],
                       settled=r['settled'],expiry=r['expiry'])
            observed.append(delta)
        ws=sum(x['win'] for x in observed)
        ls=sum(x['loss'] for x in observed)
        p=sum(comb(ws+ls,j) for j in range(ws,ws+ls+1))/2**(ws+ls)
        active=[r for r in observed if r['gate']]
        sums=('miss_difference','competing_difference','old_late_new','competing_late_new','old_late_recovered',
              'competing_late_recovered','control_bytes','scans','examined','elapsed_ns','prb_slots','early_prb',
              'earlier','critical_overlap','critical_witnesses','critical3_overlap','critical3_witnesses','overlap_recovered','overlap_submitted_recovered')
        summary={k:sum(r[k] for r in observed) for k in sums}
        overall[arm]=dict(summary,n=len(observed),active=len(active),compliant=sum(r['success'] for r in trajectories),
                          total_misses=sum(len(r['late']) for r in trajectories),wins=ws,losses=ls,p=p,
                          settled_p50=med([r['settled']/MS for r in active]),
                          settle_to_reply_p50=med([(r['reply']-r['settled'])/MS for r in active if r['reply'] is not None]),
                          request_p50=med([r['first_request']/MS for r in active if r['first_request'] is not None]),
                          applied_p50=med([r['first_applied']/MS for r in active if r['first_applied'] is not None]),
                          request_never_applied=sum(r['first_request'] is not None and r['first_applied'] is None for r in active),
                          grant_target=sum(r['total_target_prbs'] for r in trajectories),
                          grant_rival=sum(r['total_competing_prbs'] for r in trajectories),
                          critical_overlap_among_advanced=sum(r['critical_overlap'] for r in observed))
        if verbose:
            overall[arm]['pairs']=observed
    return overall


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('panel')
    p.add_argument('--comparator',default='expiry',choices=('expiry','local_expiry'))
    a=p.parse_args()
    rows=json.loads((ROOT/f'{a.panel}_metrics.json').read_text())
    result=dict(overall=score(rows,True,a.comparator),
                splits={'/'.join(map(str,k)):score(v,False,a.comparator) for k,v in
                        group(rows,('channel','older','shift','volume')).items()})
    (ROOT/f'{a.panel}_{a.comparator}_summary.json').write_text(json.dumps(result,indent=2)+'\n')
    for k,r in result['overall'].items():
        print(k,r['n'],r['active'],r['compliant'],r['wins'],r['losses'],
              r['total_misses'],r['old_late_new'],r['competing_late_new'],
              r['earlier'],r['critical_overlap'],r['settled_p50'],r['request_p50'],r['applied_p50'])
