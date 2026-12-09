"""Rate-4/7 ablation of transport-byte feasibility versus old backlog and stock service."""
from collections import Counter, deque
import csv
import heapq
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
V04 = ROOT.parent / '2026-12-07_huong3_sys2_xhigh'
sys.path.insert(0, str(ROOT.parent/'2026-12-07_huong3_sys2'/'audit'))
from native_packets import event_replay

MS=1_000_000
START=320
LAST=388
UNIT=530


def fifo(jobs, capacities):
    """Jobs arrive in EDF order. Send whole queues with no discards."""
    queue=deque()
    pending=deque(jobs)
    counts=Counter()
    completion={}
    for t in sorted(capacities):
        while pending and pending[0][0]<=t:
            queue.append(pending.popleft())
        free=capacities[t]
        while queue and free:
            ready,deadline,job,remaining,scope=queue.popleft()
            sent=min(remaining,free)
            free-=sent
            if remaining>sent:
                queue.appendleft((ready,deadline,job,remaining-sent,scope))
            else:
                completion[job]=t
                counts[scope]+=t<=deadline
    return counts,completion


def quota(groups, capacities, unit=UNIT):
    """Max integer admissions with monotone releases/deadlines via difference constraints."""
    n=len(groups)
    slots=[0]
    low=min(capacities)
    for t in range(low,max(capacities)+1):
        slots.append(slots[-1]+capacities[t])
    edges=[[] for _ in range(n+1)]
    for i,(ready,_deadline,amount) in enumerate(groups):
        edges[i].append((i+1,amount))
        edges[i+1].append((i,0))
        for j in range(i,n):
            deadline=groups[j][1]
            available=slots[deadline-low+1]-slots[ready-low]
            edges[i].append((j+1,max(0,available//unit)))
    dist=[float('inf')]*(n+1)
    dist[0]=0
    todo=[(0,0)]
    while todo:
        nextdist,v=heapq.heappop(todo)
        if nextdist!=dist[v]:
            continue
        for w,val in edges[v]:
            if nextdist+val<dist[w]:
                dist[w]=nextdist+val
                heapq.heappush(todo,(dist[w],w))
    accepted=[int(b-a) for a,b in zip(dist,dist[1:])]
    check=[(r,d,(i,k),unit,'new') for i,((r,d,_),a) in enumerate(zip(groups,accepted,strict=True)) for k in range(a)]
    assert fifo(check,capacities)[0]['new']==sum(accepted)
    return sum(accepted)


def subtract_old(old,capacities):
    """Reserve old bytes first, preserving their EDF slot deadlines."""
    residual=capacities.copy()
    q=deque(old)
    met=0
    for t in residual:
        while q and residual[t]>0:
            r,d,i,amount,scope=q.popleft()
            if r>t:
                q.appendleft((r,d,i,amount,scope))
                break
            send=min(amount,residual[t])
            residual[t]-=send
            if send<amount:
                q.appendleft((r,d,i,amount-send,scope))
            else:
                met+=t<=d
    return met,residual


def jobs_and_capacity(source,check):
    ingress,submitted,received,_,_,_,_=event_replay(source,check)
    at=START*MS
    new=[(a//MS+1,(a+9*MS)//MS,i,size,'new')
         for i,(a,size) in sorted(ingress.items(),key=lambda pair:(pair[1][0],pair[0])) if at<=a<368*MS]
    needed={i for i,(a,_) in ingress.items() if a<at<submitted.get(i,float('inf'))}
    pieces=Counter()
    grant=Counter()
    with source.open(newline='') as reader:
        for row in csv.DictReader(reader):
            t=int(row['t_ns'])
            if row['kind']=='piece' and t<=at:
                pieces[int(row['seq'])]+=int(row['bytes'])
            if row['kind']=='dci_new' and row['site']=='0' and at<t<=LAST*MS:
                assert t%MS==0
                grant[t//MS]+=int(row['bytes'])
    old=[(START+1,(a+9*MS)//MS,i,size-pieces[i],'old')
         for i,(a,size) in sorted(ingress.items(),key=lambda item:(item[1][0],item[0])) if i in needed]
    assert all(amount>0 for _,_,_,amount,_ in old)
    actual_new=sum(received.get(i,float('inf'))<=ingress[i][0]+12*MS for _,_,i,_,_ in new)
    actual_old=sum(received.get(i,float('inf'))<=ingress[i][0]+12*MS for _,_,i,_,_ in old)
    return old,new,actual_old,actual_new,{t:grant[t] for t in range(START+1,LAST+1)}


def run():
    cap={t:2196 for t in range(START+1,LAST+1)}
    longer={t:2292 for t in cap}
    data=[]
    for rec in json.loads((V04/'native/pilot/manifest.json').read_text()):
        if rec['arm']!='stock' or rec['rate']==1:
            continue
        old,new,actual_old,actual,grants=jobs_and_capacity(V04/'native'/rec['path'],rec['sha256'])
        groups=[(r,d,n) for (r,d),n in sorted(Counter((r,d) for r,d,*_ in new).items())]
        old_on_time,left=subtract_old(old,cap)
        old25,left25=subtract_old(old,longer)
        counts={
            'native':actual,
            'peak_no_old_admit':quota(groups,cap),
            'peak_no_old_fifo':fifo(new,cap)[0]['new'],
            'peak_keep_old_fifo':fifo(old+new,cap)[0]['new'],
            'peak_keep_old_admit':quota(groups,left),
            'peak25_keep_old_admit':quota(groups,left25),
            'new_dci_keep_old_fifo':fifo(old+new,grants)[0]['new'],
        }
        data.append({**{k:rec[k] for k in ('id','rate','distance','background','prefill')},
                     'old':len(old),'old_bytes':sum(j[-2] for j in old),'old_native_ontime':actual_old,
                     'old_peak24_ontime':old_on_time,'old_peak25_ontime':old25,
                     'eligible':len(new),'on_time':counts,
                     'compliant':{k:20*(len(new)-val)<=len(new) for k,val in counts.items()}})
    return data


def exhaustive():
    checks=0
    for caps in product(range(1,4),repeat=3):
        budget=dict(zip(range(3),caps,strict=True))
        for a,b,c in product(range(3),repeat=3):
            groups=[(0,1,a),(1,2,b),(2,2,c)]
            true=max(sum(pick) for pick in product(range(a+1),range(b+1),range(c+1))
                     if fifo([(r,d,(i,k),2,'new') for i,((r,d,_),n) in
                              enumerate(zip(groups,pick,strict=True)) for k in range(n)],budget)[0]['new']==sum(pick))
            assert quota(groups,budget,2)==true
            checks+=1
    return checks


if __name__=='__main__':
    d=run()
    print(json.dumps({'tests':exhaustive(),'cases':d,
        'compliant':{str(rate):dict(Counter(k for x in d if x['rate']==rate for k,yes in
                                           x['compliant'].items() if yes)) for rate in (4,7)}},indent=2))
