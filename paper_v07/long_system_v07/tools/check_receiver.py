"""Check final manuscript result anchors against archived source-derived metrics."""
import argparse
import json
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
arg=p.parse_args()
root=Path(__file__).resolve().parents[1]
findings=(root/'sections/receiver_findings.tex').read_text()
mac_text=(root/'sections/mac_comparison.tex').read_text()
ledger=json.loads((root/'ledger/receiver.json').read_text())
witness=json.loads((arg.source/'loss_witness.json').read_text())
for c in ('epa','eva'):
    e=ledger[c]
    assert e['old_pass'] and e['competitor_pass'] and not e['utility']
    assert e['gains']==e['losses']==0
    assert all(r['n']==162 for r in e['arms'].values())
    assert e['arms']['ack1000_g4_r16']['median_first']==345
    assert e['arms']['ack4000_g4_r16']['median_first']==347
    assert e['arms']['expiry_g4']['median_first']==348
    assert (e['arms']['radio3_now']['compliant'],e['arms']['ack1000_g4_r16']['compliant'])=={
        'epa':(87,86),'eva':(72,73)}[c]
    event=witness[f'truth_{c}'][0]
    assert (event['incumbent_misses'],event['candidate_misses'],event['total'])=={
        'epa':(10,19,216),'eva':(28,7,216)}[c]
    assert [e['active_request']['request_min'],e['active_request']['request_max']]==[280,496]
    assert str(e['arms']['radio3_now']['compliant']) in findings
    assert str(e['arms']['ack1000_g4_r16']['compliant']) in findings
mac=json.loads((arg.source/'mac_confirm.json').read_text())['overall']
for a,n,m in [('radio3_now',53,7473),('ack1000_g4_r16',56,6888),('mac0_g4',56,6740),('mac2000_g4',56,6865)]:
    assert mac[a]['n']==108 and (mac[a]['compliant'],mac[a]['late'])==(n,m)
    assert mac[a]['packet']['bg_reversed']==0
    assert mac[a]['pairs'].get('radio3_now',{}).get('old_336_reversal',0)==0
    assert str(n) in mac_text
print('PASS: both receiver panels, original endpoint reversals, paired witnesses, control bytes, and transmitter comparator.')
