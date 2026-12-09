"""Diagnostic reuse of exposed EVA cases to test protecting the full pre-route cohort."""
from fit2_study import capture, experiment, loan
for t in (340,344,348):
    arm=f'queue_g3_b44_t{t}_fit'
    loan.LOANS[arm]=('queue',3,44,2120,t)
    experiment.ARMS[arm]=experiment.ARMS['radio3_now']
if __name__=='__main__':
    loan.capture=capture
    loan.main()
