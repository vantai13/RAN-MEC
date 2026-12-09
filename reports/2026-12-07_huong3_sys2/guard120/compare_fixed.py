"""Paired comparison of the locked 120 m policy with the unchanged SYS1 baseline."""
import json
import score

rows = score.read('guard120_truth')
receipt = json.loads((score.ROOT/'calibration.json').read_text())
pair = receipt['pair']
cases = [(row['id'], score.assess(row,12,pair), score.assess(row,12,(2,3))) for row in rows]
out = {}
for name,index in (('guard120',1),('fixed_sys1',2)):
    decisions = [case[index] for case in cases]
    out[name] = {key: value for key,value in
                 [('valid',sum(m['valid'] for m in decisions)),
                  ('true_approvals',sum(m['approve'] and m['compliant'] for m in decisions)),
                  ('false_approvals',sum(m['approve'] and m['compliant'] is False for m in decisions))]}
out['correct_approval_gain_ids'] = [i for i,new,old in cases if new['compliant'] and new['approve'] and not old['approve']]
out['correct_approval_loss_ids'] = [i for i,new,old in cases if new['compliant'] and old['approve'] and not new['approve']]
out['invalid_ids'] = [i for i,new,_ in cases if not new['valid']]
assert all(new['compliant'] == old['compliant'] for _,new,old in cases)
print(json.dumps(out,indent=2))
