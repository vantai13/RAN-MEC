"""Focused exploration of repair budgets and early/late timing with demand coverage."""
from pathlib import Path
import experiment
import fit_study as fit

loan=fit.loan
for groups in (2,3):
    for start in (324,332):
        for mode in ('fixed','queue'):
            a=f'{mode}_g{groups}_b44_t{start}_fit'
            loan.LOANS[a]=(mode,groups,44,2120,start)
            experiment.ARMS[a]=experiment.ARMS['radio3_now']


def capture(row, arm, folder, control_delay):
    mode, groups, budget, threshold, start=loan.LOANS[arm]
    return experiment.capture(
        row,arm,folder,control_delay,binary_dir=Path(__file__).resolve().parent/'fit2',
        extra=dict(loanMode=mode,loanGroups=groups,loanBudget=budget,loanThreshold=threshold,
                   loanFixedStart=start,loanCap=arm.endswith('_cap'),loanFit=arm.endswith('_fit')))


if __name__=='__main__':
    loan.capture=capture
    loan.main()
