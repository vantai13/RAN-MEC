"""Compare larger post-retirement headroom under the same fit guard."""
from itertools import product
from pathlib import Path

import study
from study import experiment, loan_study

for groups,reserve in product((4,5),(16,546)):
    a=f'ack1000_g{groups}_r{reserve}'
    study.ARMS[a]=('queue',groups,336,1,1000,0,reserve)
for groups in (4,5):
    a=f'expiry_g{groups}'
    study.ARMS[a]=('queue',groups,348,0,1000,0,16)
study.ARMS['ack4000_g4_r16']=('queue',4,336,1,4000,0,16)
study.ARMS['acklost_g4']=('queue',4,336,1,1000,1,16)
study.ARMS['timed340_g4']=('queue',4,340,0,1000,0,16)
for arm,(mode,groups,start,*_) in study.ARMS.items():
    loan_study.LOANS[arm]=(mode,groups,44,2120,start)
    experiment.ARMS[arm]=experiment.ARMS['radio3_now']


def capture(row,arm,folder):
    mode,groups,start,retire,rtt,drop,reserve=study.ARMS[arm]
    return experiment.capture(row,arm,folder,0,binary_dir=Path(__file__).resolve().parent/'boost',
                              extra=dict(loanMode=mode,loanGroups=groups,loanBudget=44,
                                         loanThreshold=2120,loanFixedStart=start,loanCap=0,loanFit=1,
                                         retireGate=retire,roundTripUs=rtt,loseRetirement=drop,
                                         sourceReserve=reserve))


if __name__=='__main__':
    study.capture=capture
    study.main()
