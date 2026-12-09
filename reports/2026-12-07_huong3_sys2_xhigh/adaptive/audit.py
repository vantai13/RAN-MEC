"""Independently reproduce label, premise validity and paired differences from native bytes."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
SYS2=ROOT.parents[1]/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(SYS2/'audit'))
from native_packets import from_events, literal_fifo


def check(split):
    manifest={ (r['id'],r['arm']):r for r in json.loads((ROOT/split/'manifest.json').read_text())}
    readout={(r['id'],r['arm']):r for r in map(json.loads,(ROOT/split/'case_results.jsonl').read_text().splitlines())}
    arms=defaultdict(dict)
    assert set(manifest)==set(readout)
    for key,row in manifest.items():
        actual=from_events(ROOT/row['path'],row['sha256'])
        reported=readout[key]['label3']
        assert actual['plan_matches'] and not actual['stage1_drops']
        bound=literal_fifo(actual['plan'],actual['qtx'],[3]*68,9)
        valid=actual['min_whole_supported']>=3 and actual['maximum_tail_ns']<=3_000_000
        compliant=actual['compliant'][12]
        approve=20*bound<=actual['n']
        assert (bound,valid,compliant,approve,actual['misses'][12]) == tuple(
            reported[k] for k in ('bound','valid','compliant','approve','packet_misses'))
        arms[row['arm']][row['id']]={'rate':row['rate'],'valid':valid,'compliant':compliant,'approve':approve,
                                   'qtx':actual['qtx'],'tail_ns':actual['maximum_tail_ns'],
                                   'floor3_missing':sum(n<min(q,3) for n,q in zip(actual['service_observed'],actual['backlogs'],strict=True))}
    controls, treatment = arms['stock'],arms['c14_q2']
    assert set(controls)==set(treatment)
    ds=Counter()
    witnesses=[]
    for i,stock in controls.items():
        arm=treatment[i]
        assert stock['rate']==arm['rate']
        ds['actual_compliance_gain']+=not stock['compliant'] and arm['compliant']
        ds['actual_compliance_loss']+=stock['compliant'] and not arm['compliant']
        if stock['rate']>1:
            continue
        ds['issued_each']+=1
        ds['correct_stock']+=stock['approve'] and stock['compliant']
        ds['correct_adaptive']+=arm['approve'] and arm['compliant']
        ds['index_saved']+=not stock['valid'] and arm['valid']
        ds['index_harmed']+=stock['valid'] and not arm['valid']
        ds['correct_valid_gain']+=(arm['approve'] and arm['compliant'] and arm['valid']) and not (
                                stock['approve'] and stock['compliant'] and stock['valid'])
        ds['correct_valid_loss']+=(stock['approve'] and stock['compliant'] and stock['valid']) and not (
                                arm['approve'] and arm['compliant'] and arm['valid'])
        if not arm['valid']:
            witnesses.append({'id':i,'distance':manifest[i,'c14_q2']['distance'],'qtx':arm['qtx'],
                              'tail_ns':arm['tail_ns'],'floor3_missing':arm['floor3_missing']})
    for k in ('actual_compliance_gain','actual_compliance_loss','correct_valid_loss','index_harmed'):
        ds[k]+=0
    return {'checked':len(manifest),'pair_counts':dict(ds),'remaining_invalid':witnesses}


if __name__=='__main__':
    print(json.dumps({split:check(split) for split in ('truth','shift')},indent=2))
