"""Render the mixed-panel timing and SLO comparisons from the locked summary."""
from pathlib import Path
import json

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

ROOT = Path(__file__).resolve().parent
ORDER = [('incumbent', 'Incumbent'), ('expiry', 'Fixed expiry'), ('local_expiry', 'Local expiry'),
         ('ideal', 'Ideal'), ('rtt0', 'Poll 0'), ('rtt500', '0.5 ms'),
         ('rtt1000', '1 ms'), ('rtt2000', '2 ms'), ('rtt4000', '4 ms'),
         ('rtt8000', '8 ms'), ('lost', 'Lost'), ('mac0', 'MAC 0'), ('mac2', 'MAC 2')]


def main():
    summary = json.loads((ROOT/'mixed_expiry_summary.json').read_text())['overall']
    arms, labels = zip(*ORDER)
    data = [summary[arm] for arm in arms]
    x = np.arange(len(arms))
    gate = data[0]['active']
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(8.6,4.9),
                             layout='constrained', gridspec_kw={'height_ratios':[3,2]})
    a,b = axes
    a.bar(x,[d['earlier'] for d in data],color='#356a95',width=.67,
          label='First borrowed grant before 348 ms')
    a.bar(x,[d['critical_overlap'] for d in data],color='#cf8751',width=.67,
          label='Overlaps expiry-baseline opportunity proxy')
    a.set_ylabel(f'Episodes of {gate} gate-open')
    a.legend(loc='upper left',frameon=False,ncol=1,fontsize=8.8)
    a.set_ylim(0,max(d['earlier'] for d in data)+2)
    a.yaxis.set_major_locator(MaxNLocator(integer=True))
    b.bar(x-.17,[d['wins'] for d in data],width=.32,color='#177c67',label='SLO wins')
    b.bar(x+.17,[-d['losses'] for d in data],width=.32,color='#a34343',label='SLO losses')
    b.axhline(0,color='#667580',linewidth=.8)
    b.set_ylabel('Paired SLO flips\nvs fixed expiry')
    b.set_xticks(x,labels,rotation=24,ha='right')
    b.set_ylim(min(-1.4,-max(d['losses'] for d in data)-.6),
               max(1.8,max(d['wins'] for d in data)+.9))
    b.legend(loc='upper right',frameon=False,ncol=2,fontsize=8.8)
    for ax in axes:
        ax.grid(axis='y',alpha=.18)
        ax.set_axisbelow(True)
        for side in ('right','top'):
            ax.spines[side].set_visible(False)
    fig.savefig(ROOT/'sys4_timing.pdf')
    plt.close(fig)


if __name__=='__main__':
    main()
