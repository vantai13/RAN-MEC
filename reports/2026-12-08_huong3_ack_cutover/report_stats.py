"""Compare service, protection, signalling and duration on paired panels."""
from collections import Counter
import argparse
import json
from study import compare, loan_compare, ARMS

def report(panel):
    s=loan_compare.summary(panel)
    rows=compare.load(panel)
    for arm, data in s['overall'].items():
        r=list(rows[arm].values())
        opened=[x for x in r if x['radio_open']]
        first=[x['first_loan'] for x in opened if x['first_loan'] is not None]
        if ARMS[arm][3]:
            reference=rows['radio3_now']
            for x in r:
                assert x['old_336']==reference[x['id']]['old_336'], (panel,arm,x['id'])
        data['control']=dict(active=len(opened),
            compliant_active=sum(x['compliant'] for x in opened), loan_first=first,
            rtt_us=ARMS[arm][4], requested_bytes=[x['request_bytes'] for x in r],
            ack_bytes=sum(x['reply_bytes'] for x in r), issued=len(first),
            retired_receipts=sum(x['reported_at'] is not None for x in r), 
            starts_by_tti=Counter(first))
    return s

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('panel')
    print(json.dumps(report(p.parse_args().panel),indent=2))
