"""Mechanism diagnostic using transmitter completion hints and guard times."""
from pathlib import Path
import boost_study
import study

for gap in (0,1000,2000,3000):
    a=f'mac{gap}_g4'
    study.ARMS[a]=('queue',4,336,0,1000,0,16)
    study.loan_study.LOANS[a]=('queue',4,44,2120,336)
    study.experiment.ARMS[a]=study.experiment.ARMS['radio3_now']

def capture(row,arm,folder):
    mode,groups,start,retire,rtt,drop,reserve=study.ARMS[arm]
    mac=arm.startswith('mac')
    gap=int(arm.removesuffix('_g4')[3:]) if mac else 0
    return study.experiment.capture(row,arm,folder,0,binary_dir=Path(__file__).resolve().parent/'mac',
                 extra=dict(loanMode=mode,loanGroups=groups,loanBudget=44,
                            loanThreshold=2120,loanFixedStart=start,loanCap=0,
                            loanFit=1,retireGate=retire,roundTripUs=rtt,
                            loseRetirement=drop,sourceReserve=reserve,macDrain=mac,macGapUs=gap))

if __name__=='__main__':
    study.capture=capture
    study.main()
