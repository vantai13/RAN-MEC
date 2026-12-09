"""Verify an explicit fresh card and score the comparison without re-running it."""
import argparse
import json
from pathlib import Path

from loan_compare import summary
from compare import load

ROOT=Path(__file__).resolve().parent


def validate(panel, candidate, comparator):
    d=summary(panel)
    a=d['overall'][candidate]
    ref=d['overall']['radio3_now']
    b=d['overall'][comparator]
    p=a['pairs']['radio3_now']
    ab=a['pairs'][comparator]
    count=a['packet']
    rows=load(panel)
    r0=rows['radio3_now']
    active=[i for i,x in r0.items() if x['radio_open']]
    gains=sum(rows[candidate][i]['compliant'] and not r0[i]['compliant'] for i in active)
    losses=sum(r0[i]['compliant'] and not rows[candidate][i]['compliant'] for i in active)
    clauses={
        'activation_gain_pp10':bool(active) and (gains-losses)/len(active)>=.10,
        'positive_whole_panel':p['gained']>p['lost'],
        'main_paired_p_lt_05':p['p_one_sided']<.05,
        'old320_zero':p['old_320_reversal']==0,
        'old336_zero':p['old_336_reversal']==0,
        'competing_delivery_at_least_98pct':a['bg_rx']>=.98*ref['bg_rx'],
        'competing_no_extra_total_misses':a['bg_late']<=ref['bg_late'],
        'competing_no_per_packet_reversal':count.get('bg_reversed',0)==0,
    }
    strategy=ab['gained']>=ab['lost'] and count['commanded_loan_slot_groups']<b['packet']['commanded_loan_slot_groups']
    return {'panel':panel,'candidate':candidate,'comparator':comparator,'clauses':clauses,
            'joint_pass':all(clauses.values()),'lower_cost_no_observed_compliance_loss_vs_actuator':strategy,
            'active_n':len(active),'active_gains':gains,'active_losses':losses,'summary':d}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('panel')
    p.add_argument('candidate')
    p.add_argument('comparator')
    a=p.parse_args()
    print(json.dumps(validate(a.panel,a.candidate,a.comparator),indent=2))
