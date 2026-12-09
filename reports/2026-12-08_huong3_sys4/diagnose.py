"""Descriptive post-capture diagnostics using the locked SYS4 outputs."""
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
MS = 1_000_000


def read(name):
    return json.loads((ROOT / name).read_text())


def panel(name, comparator):
    score = read(f'{name}_{comparator}_summary.json')['overall']
    rows = read(f'{name}_metrics.json')
    keyed = {(r['id'],r['arm']):r for r in rows}
    out={}
    for arm, summary in score.items():
        pairs = summary['pairs']
        advanced = []
        differences = []
        receipts = []
        different_labels_without_changed_early_grant = []
        loads = []
        scans = []
        logical_bytes = []
        logical_bytes_active = []
        baseline_misses_to_slo = []
        new_overlap = new_overlap3 = new_recovered = new_recovered_submitted = 0
        outcomes = {'wins_with_earlier_grant': [], 'losses_with_earlier_grant': [],
                    'wins_without_earlier_grant': [], 'losses_without_earlier_grant': []}
        for p in pairs:
            ref = keyed[p['id'],comparator]
            case = keyed[p['id'],arm]
            if p['gate']:
                if ref['first_applied'] is not None and case['first_applied'] is not None:
                    advance = (ref['first_applied']-case['first_applied'])/MS
                    differences.append(advance)
                    if advance>0:
                        advanced.append(advance)
                        baseline_misses_to_slo.append(max(0,len(ref['late'])-ref['offered']//20))
                else:
                    advance = 0
                grant_case={t:g for t,g,_ in case['applied'] if t<348*MS}
                grant_ref={t:g for t,g,_ in ref['applied'] if t<348*MS}
                old_late = set(ref['old'])
                new_at_risk = {i for t in grant_case for i in ref['critical'].get(str(t//MS),())
                               if i not in old_late}
                new_at_risk3 = {i for t in grant_case for i in ref['critical3'].get(str(t//MS),())
                                if i not in old_late}
                new_winners = new_at_risk - set(case['late'])
                new_overlap += bool(new_at_risk)
                new_overlap3 += bool(new_at_risk3)
                new_recovered += len(new_winners)
                new_recovered_submitted += len(new_winners & set(case['overlap_ids']))
                if grant_case != grant_ref:
                    a,b = len(set(ref['late'])-set(case['late'])),len(set(case['late'])-set(ref['late']))
                    loads.append((a,b))
                elif arm!='incumbent' and case['late']!=ref['late']:
                    different_labels_without_changed_early_grant.append(p['id'])
                for status in ('wins','losses'):
                    if (p['win'] if status=='wins' else p['loss']):
                        key = f'{status}_{"with" if advance>0 else "without"}_earlier_grant'
                        outcomes[key].append(p['id'])
            if case['reply'] is not None:
                receipts.append(case['reply']/MS)
            if case['control_bytes']:
                logical_bytes.append(case['control_bytes'])
                if case['gate']:
                    logical_bytes_active.append(case['control_bytes'])
            if case['scans']:
                scans.append(case['elapsed_ns']/case['scans'])
        out[arm]={'common_first_grant_pairs':len(differences),
                  'earlier_than_reference':len(advanced),
                  'advanced_grant_p50_ms':median(advanced) if advanced else None,
                  'all_paired_grant_advance_p50_ms':median(differences) if differences else None,
                  'different_early_grant_schedule':len(loads),
                  'baseline_met_slo_already_in_early_pairs':baseline_misses_to_slo.count(0),
                  'baseline_misses_to_save_in_early_pairs':sorted(baseline_misses_to_slo),
                  'different_labels_without_changed_early_grant':different_labels_without_changed_early_grant,
                  'new_strictly_after_switch_overlap':new_overlap if comparator=='expiry' else None,
                  'new_strictly_after_switch_overlap_3ms':new_overlap3 if comparator=='expiry' else None,
                  'new_strictly_after_switch_overlap_recovered':new_recovered if comparator=='expiry' else None,
                  'new_strictly_after_switch_overlap_recovered_submitted_same_slot':new_recovered_submitted if comparator=='expiry' else None,
                  'protected_recovered_in_different_early_grant':sum(a for a,_ in loads),
                  'protected_harmed_in_different_early_grant':sum(b for _,b in loads),
                  'reply_absolute_p50_ms':median(receipts) if receipts else None,
                  'p50_of_arm_episode_avg_scan_ns':median(scans) if scans else None,
                  'logical_report_bytes_range_p50':[min(logical_bytes),median(logical_bytes),max(logical_bytes)] if logical_bytes else None,
                  'logical_report_bytes_range_p50_gate_active':[min(logical_bytes_active),median(logical_bytes_active),max(logical_bytes_active)] if logical_bytes_active else None,
                  **outcomes}
    return out


def main():
    output={}
    for name in ('mixed','sensitivity'):
        output[name]={comparator:panel(name,comparator) for comparator in ('expiry','local_expiry')}
    (ROOT/'timing_posthoc.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    main()
