"""Fresh competitor-burst panel with demand-blind budgets matched in expectation."""
from fit2_study import capture, experiment, loan

real_cases = experiment.cases
experiment.cases = lambda first, repeat, channel: [
    row for row in real_cases(first,repeat,channel) if row['background']==1
]
loan.LOANS['blind_g2_b23_t332'] = ('fixed',2,23,2120,332)
loan.LOANS['blind_g3_b15_t332'] = ('fixed',3,15,2120,332)
for arm in ('blind_g2_b23_t332','blind_g3_b15_t332'):
    experiment.ARMS[arm]=experiment.ARMS['radio3_now']
if __name__=='__main__':
    loan.capture=capture
    loan.main()
