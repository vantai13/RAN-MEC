"""Read-only exploratory contrasts from locked SYS5 scored candidate traces."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import median

ROOT=Path(__file__).resolve().parent
MS=1_000_000


def load(path):
    return json.loads(path.read_text())


def good(r):
    return 20*len(r['late'])<=r['offer']


def percentiles(samples):
    if not samples:
        return None
    q=sorted(samples)
    return {'n':len(q),'median_ms':median(q),'p95_ms':q[int((len(q)-1)*.95)]}


def timing(rows):
    parts=defaultdict(list)
    for r in rows:
        with (ROOT/'eval'/r['path']).open() as f:
            events=defaultdict(dict)
            for row in csv.DictReader(f):
                k=row['kind']
                if k in ('app','cpu_start','cpu_done','tx','ing','reassemble'):
                    events[k][int(row['seq'])]=(int(row['t_ns']),int(row['site']))
        for i,(release,site) in events['app'].items():
            if not 336*MS<=release<368*MS:
                continue
            label=(r['profile'],site)
            start=events['cpu_start'][i][0]; done=events['cpu_done'][i][0]
            parts[(*label,'app_to_cpu_done')].append((done-release)/MS)
            parts[(*label,'cpu_wait')].append((start-release)/MS)
            if i in events['ing']:
                entry=events['ing'][i][0]
                parts[(*label,'cpu_to_rlc')].append((entry-done)/MS)
                if i in events['reassemble']:
                    completion=events['reassemble'][i][0]
                    parts[(*label,'rlc_to_reassembly')].append((completion-entry)/MS)
    return {'/'.join(map(str,k)):percentiles(v) for k,v in sorted(parts.items())}


def main():
    folder=ROOT/'eval'
    records=load(folder/'candidate_outcomes.json')
    policies=load(folder/'decisions.json')
    keyed={(r['id'],r['arm']):r for r in records}
    result={}
    for radio,decision in policies.items():
        strong=decision['strong']
        local=decision['local']
        stage={}
        for profile in range(4):
            paired=[x for x in decision['pairs'] if x['profile']==profile]
            stats={'cases':len(paired),'full_sla':{},'full_misses':{},
                   'mixed_candidate_labels':0,'packet_change_cases':0,'case_witnesses':[]}
            for offset in (0,4,8):
                arm=f'{radio}{offset}'
                stats['full_sla'][arm]=sum(good(keyed[x['id'],arm]) for x in paired)
                stats['full_misses'][arm]=sum(len(keyed[x['id'],arm]['late']) for x in paired)
            for x in paired:
                case=x['id']
                options=[keyed[case,f'{radio}{offset}'] for offset in (0,4,8)]
                stats['mixed_candidate_labels']+=len({good(r) for r in options})>1
                stats['packet_change_cases']+=len({tuple(r['late']) for r in options})>1
                incumbent=keyed[case,x['arms'][strong]]
                best=keyed[case,x['arms']['oracle']]
                joint=keyed[case,x['arms']['joint']]
                simpler=keyed[case,x['arms'][local]]
                if good(best)!=good(incumbent) or good(joint)!=good(simpler):
                    stats['case_witnesses'].append(dict(id=case,run=best['run'],channel=best['channel'],
                        rate=best['rate'],distance=best['distance'],base=incumbent['arm'],oracle=best['arm'],
                        local=simpler['arm'],joint=joint['arm'],offered=best['offer'],
                        base_misses=len(incumbent['late']),oracle_misses=len(best['late']),
                        newly_late_old=sorted(set(best['old'])-set(incumbent['old'])),
                        newly_late_rival=sorted(set(best['rival'])-set(incumbent['rival']))))
            stage[str(profile)]=stats
        result[radio]=stage
    result['timings_inc4']=timing([r for r in records if r['arm']=='inc4'])
    (ROOT/'eval'/'diagnostics.json').write_text(json.dumps(result,indent=2)+'\n')
    for radio in ('inc','loan'):
        for profile,stat in result[radio].items():
            print(radio,profile,stat['full_sla'],stat['full_misses'],stat['mixed_candidate_labels'],
                  stat['packet_change_cases'],[(x['id'],x['base_misses'],x['oracle_misses'])
                                               for x in stat['case_witnesses']])


if __name__=='__main__':
    main()
