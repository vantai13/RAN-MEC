"""Exact solvable prefix-difference admission oracle for fixed slotted byte capacity."""
from collections import Counter,deque
from itertools import product
import csv
import heapq
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
SYS2=ROOT.parent/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(SYS2/'audit'))
from native_packets import event_replay

MS=1_000_000
SDU=530


def prefix_solution(groups, byte_capacity, unit):
    count=len(groups)
    edges=[[] for _ in range(count+1)]
    for i,(release,_,amount) in enumerate(groups):
        edges[i].append((i+1,amount))
        edges[i+1].append((i,0))
        for j in range(i,count):
            deadline=groups[j][1]
            edges[i].append((j+1,byte_capacity*(deadline-release+1)//unit))
    dist=[float('inf')]*(count+1)
    dist[0]=0
    heap=[(0,0)]
    while heap:
        d,node=heapq.heappop(heap)
        if d!=dist[node]:
            continue
        for end,weight in edges[node]:
            if d+weight<dist[end]:
                dist[end]=d+weight
                heapq.heappush(heap,(d+weight,end))
    admitted=[b-a for a,b in zip(dist,dist[1:])]
    assert all(0<=n<=g[2] for n,g in zip(admitted,groups,strict=True))
    assert check_edf(groups,admitted,byte_capacity,unit)
    return admitted


def check_edf(groups,admitted,byte_capacity,unit):
    if not groups:
        return True
    future=deque((slot,due,unit*n) for (slot,due,_),n in zip(groups,admitted,strict=True) if n)
    queue=deque()
    for time in range(groups[0][0],groups[-1][1]+1):
        while future and future[0][0]==time:
            _,deadline,remaining=future.popleft()
            queue.append((deadline,remaining))
        room=byte_capacity
        while room and queue:
            due,outstanding=queue[0]
            if due<time:
                return False
            served=min(outstanding,room)
            room-=served
            if served==outstanding:
                queue.popleft()
            else:
                queue[0]=(due,outstanding-served)
        if queue and queue[0][0]==time:
            return False
    return not queue and not future


def exhaustive():
    tested=0
    for cohort,width,unit,cap in product(product(range(3),repeat=4),(1,2,3),(1,2,3),(1,2,3,4)):
        groups=[(i,i+width-1,n) for i,n in enumerate(cohort) if n]
        best=sum(prefix_solution(groups,cap,unit))
        real=max((sum(candidate) for candidate in product(*(range(n+1) for _,_,n in groups))
                  if check_edf(groups,candidate,cap,unit)),default=0)
        assert real==best,(groups,unit,cap,real,best)
        tested+=1
    return tested


def evaluate(profiles):
    throughput={int(prb):int(tbs) for prb,tbs in csv.reader((HERE/'tbs.csv').open())}
    manifest=json.loads((ROOT/'native/pilot/manifest.json').read_text())
    rows=[]
    for m in manifest:
        if m['arm']!='stock' or m['rate']==1:
            continue
        arrivals,_,received,*_=event_replay(ROOT/'native'/m['path'],m['sha256'])
        arrivals={i:t for i,(t,_) in arrivals.items() if 320*MS<=t<368*MS}
        actual=sum(received.get(i,float('inf'))>t+12*MS for i,t in arrivals.items())
        r={'id':m['id'],'distance':m['distance'],'rate':m['rate'],'eligible':len(arrivals),'actual_late':actual,'scenarios':{}}
        for name,tail,prb,relax in profiles:
            group=Counter((t//MS+(0 if relax else 1),(t+(12-tail)*MS+(MS-1 if relax else 0))//MS)
                          for t in arrivals.values())
            ordered=[(t,d,n) for (t,d),n in sorted(group.items())]
            served=sum(prefix_solution(ordered,throughput[prb],SDU))
            r['scenarios'][name]={'max_on_time':served,'minimum_late':len(arrivals)-served,
                                  'compliant':20*(len(arrivals)-served)<=len(arrivals)}
        rows.append(r)
    return rows


PROFILES=[('strict_rr24_tail3',3,24,False),('strict_carrier25_tail3',3,25,False),
          ('optimistic_rr24_tail0',0,24,True),('optimistic_carrier25_tail0',0,25,True)]


if __name__=='__main__':
    cases=evaluate(PROFILES)
    metrics={rate:{'episodes':sum(r['rate']==rate for r in cases),
                   'actual_compliant':sum(r['rate']==rate and 20*r['actual_late']<=r['eligible'] for r in cases),
                   'scenarios':{name:sum(r['rate']==rate and r['scenarios'][name]['compliant'] for r in cases)
                                for name,*_ in PROFILES}} for rate in (4,7)}
    print(json.dumps({'exhaustive_checks':exhaustive(),'metrics':metrics,'episodes':cases},indent=2))
