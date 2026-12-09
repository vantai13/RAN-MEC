"""Score preregistered radio-cap arms using previously verified SYS2 labels and verifier."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
ORIGINAL = ROOT.parents[1]/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(ORIGINAL/'frontier'))
from events import read_native
from evaluate import assess,aggregate
from capture import CFG,sha

MS = 1_000_000
CUTOFF = 320*MS
STOP = 388*MS


def feedback(row):
    counts = Counter()
    source=ROOT/row['radio']
    assert sha(source)==row['radio_sha256']
    with source.open(newline='') as handle:
        for item in csv.DictReader(handle):
            tick=int(item['t_ns'])
            if item['kind']=='cqi':
                reported, forwarded = (int(item[k]) for k in ('value','forwarded'))
                assert forwarded == min(reported,row['cqi_cap'])
                if tick<CUTOFF:
                    counts['past_cqi'] += 1
                    counts['past_cqi15'] += reported==15
                if CUTOFF<tick<=STOP:
                    counts['cqi'] += 1
                    counts['clamped'] += forwarded < reported
            elif item['kind']=='harq':
                status=int(item['forwarded'])
                assert status in (0,1,2)
                if CUTOFF<=tick<STOP:
                    counts[('ack','nack','dtx')[status]] += 1
                elif CUTOFF-80*MS<=tick<CUTOFF:
                    counts[('past_ack','past_nack','past_dtx')[status]] += 1
    assert counts['past_cqi']>0
    return dict(counts)


def capture_counters(row):
    counts=Counter()
    with (ROOT/row['path']).open(newline='') as handle:
        for item in csv.DictReader(handle):
            kind=item['kind']
            time=int(item['t_ns'])
            if CUTOFF<=time<STOP and kind in ('rx','bg_rx','mac','dci_new','dci_retx'):
                count=int(item['bytes'])
                counts[kind]+=count
                if kind in ('dci_new','dci_retx') and int(item['site'])==0:
                    counts['max_prot_mcs']=max(counts['max_prot_mcs'],int(item['seq']))
    assert counts['max_prot_mcs'] <= (28 if row['cqi_cap']==15 else {14:26,13:24,12:22}[row['cqi_cap']])
    return dict(counts)


def records(panel):
    subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=ROOT/panel,check=True,stdout=sys.stderr)
    result=[]
    raw_manifest = json.loads((ROOT/panel/'manifest.json').read_text())
    # The capture manifest stores hashes and engine inputs. Add invariant trace-schema fields
    # for the historical SYS2 loader without changing the capture receipt.
    manifest_for_parser = ROOT/panel/'manifest_for_sys2_reader.json'
    rows = [r|{'rlc_sdu_bytes':530,'native_opportunities':list(range(321,389)),
               'plan_eligible':[320,368]} for r in raw_manifest]
    if not manifest_for_parser.exists():
        with manifest_for_parser.open('x') as out:
            json.dump(rows,out)
    assert rows == json.loads(manifest_for_parser.read_text())
    for row in read_native(ROOT,manifest_for_parser,460):
        assert not row['issues'] and row['arrival_verified'], (row['id'],row['issues'])
        data={k:row[k] for k in ('id','arm','ns3_seed','ns3_run','distance','rate','prefill','background',
                                'cqi_cap','q_tx','q_if','resource_prb_ttis','total_prb','path')}
        k=CFG['arms'][row['arm']][1]
        result.append({**data,'principal': assess(row,12,(k,3)), 'k2': assess(row,12,(2,3)),
                       'k3': assess(row,12,(3,3)), 'received':capture_counters(row),'feedback':feedback(row)})
    return result


def summarize(rows, baseline):
    rows=sorted(rows,key=lambda x:x['id'])
    baseline=sorted(baseline,key=lambda x:x['id'])
    assert [(r['id'],r['ns3_run'],r['distance'],r['rate'],r['prefill'],r['background']) for r in rows] == [
        (r['id'],r['ns3_run'],r['distance'],r['rate'],r['prefill'],r['background']) for r in baseline]
    trial=[r['principal']|{k:r[k] for k in ('q_tx','q_if','resource_prb_ttis','total_prb')} for r in rows]
    outcome=aggregate(trial)
    c=outcome['counts']
    known_reference=sum(r['principal']['compliant'] for r in baseline)
    n=len(rows)
    correct_valid=sum(r['valid'] and r['approve'] and r['compliant'] for r in trial)
    compliance_delta=c['compliant']-known_reference
    pairs={'gains':sum(a['principal']['compliant'] and not b['principal']['compliant'] for a,b in zip(rows,baseline,strict=True)),
           'losses':sum(b['principal']['compliant'] and not a['principal']['compliant'] for a,b in zip(rows,baseline,strict=True))}
    outcome.update(valid_correct=correct_valid,compliance_delta=compliance_delta,paired_truth_changes=pairs,
                   floor_bad_slots=sum(t['floor']['short'] for t in trial),
                   tail_bad_sdu=sum(t['tail'].get('late',0)+t['tail'].get('missing_after_due',0) for t in trial),
                   all_harq_nack=sum(r['feedback'].get('nack',0) for r in rows),
                   max_protected_mcs=max(r['received']['max_prot_mcs'] for r in rows),
                   protected_goodput_mbps=sum(r['received'].get('rx',0)*8 for r in rows)/(68000*n),
                   competing_goodput_mbps=sum(r['received'].get('bg_rx',0)*8 for r in rows)/(68000*n))
    outcome['gate'] = bool(c['compliant']>0 and c['noncompliant']>0 and
                           4*correct_valid>=c['compliant'] and 20*c['invalid_issued']<=n and
                           c['verifier_failures']==0 and 10*compliance_delta>=-n)
    return outcome


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('panel',choices=['pilot','truth','shift'])
    args=cli.parse_args()
    subprocess.run(['sha256sum','-c','score.sha256'],cwd=ROOT,check=True,stdout=sys.stderr)
    if args.panel!='pilot':
        subprocess.run(['sha256sum','-c','truth.sha256'],cwd=ROOT,check=True,stdout=sys.stderr)
    rows=records(args.panel)
    by_arm={name:[r for r in rows if r['arm']==name] for name in {r['arm'] for r in rows}}
    arms={name:summarize(arm,by_arm['stock']) for name,arm in sorted(by_arm.items())}
    chosen=None
    if args.panel=='pilot':
        pass_names=[name for name in arms if name!='stock' and arms[name]['gate']]
        chosen=min(pass_names,key=lambda name:(arms[name]['counts']['invalid_issued'],
                    -Fraction(arms[name]['valid_correct'],arms[name]['counts']['compliant']),
                    -CFG['arms'][name][0]),default=None)
    with (ROOT/args.panel/'case_results.jsonl').open('x') as output:
        for row in rows:
            output.write(json.dumps(row,separators=(',',':'))+'\n')
    print(json.dumps({'chosen':chosen,'arms':arms},indent=2))
