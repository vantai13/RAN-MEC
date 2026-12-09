"""Report fixed key comparisons and empirical harms without changing the test."""
import argparse
import json
import boost_study
from report_stats import report
from study import compare


def score(panel, candidate, fallback):
    s=report(panel)
    obs=compare.load(panel)
    rows=s['overall']
    selected=rows[candidate]
    base='radio3_now'
    expiry=selected['pairs'][fallback]
    r=selected['pairs'][base]
    active=selected['control']['active']
    old=selected['packet']
    baseline=rows[base]
    activated_refs=[r for r in obs[base].values() if r['radio_open']]
    old_case_harm=sum(bool(set(x['old_336'])-set(obs[base][i]['old_336'])) for i,x in obs[candidate].items())
    return dict(panel=panel,candidate=candidate,expiry=fallback,
                paired_gains=expiry['gained'],paired_losses=expiry['lost'],exact_p=expiry['p_one_sided'],
                gain_supported_over_expiry=expiry['gained']>expiry['lost'] and expiry['p_one_sided']<.05,
                active_gain_vs_radio=(selected['control']['compliant_active'] -
                                       sum(x['compliant'] for x in activated_refs))/active,
                preserves_old=r['old_336_reversal']==0 and r['old_320_reversal']==0,
                preserves_competing=old['bg_reversed']==0 and selected['bg_late']<=baseline['bg_late']
                                     and selected['bg_rx']>=.98*baseline['bg_rx'],
                old_case_harm=old_case_harm,
                result=s)

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('panel')
    cli.add_argument('candidate')
    cli.add_argument('fallback')
    a=cli.parse_args()
    print(json.dumps(score(a.panel,a.candidate,a.fallback),indent=2))
