"""Trial of prefix demand-aware lending with its same-parameter controls."""
from pathlib import Path
import experiment
import loan_study as loan

for a, s in tuple(loan.LOANS.items()):
    if a.endswith('_b16') or a in ('long_g2','long_g1'):
        loan.LOANS[f'{a}_fit']=s
        experiment.ARMS[f'{a}_fit']=experiment.ARMS['radio3_now']


def capture(row, arm, folder, control_delay):
    mode, groups, budget, threshold, start=loan.LOANS[arm]
    return experiment.capture(
        row,arm,folder,control_delay,binary_dir=Path(__file__).resolve().parent/'fit',
        extra=dict(loanMode=mode,loanGroups=groups,loanBudget=budget,loanThreshold=threshold,
                   loanFixedStart=start,loanCap=arm.endswith('_cap'),loanFit=arm.endswith('_fit')))


if __name__=='__main__':
    loan.capture=capture
    loan.main()
