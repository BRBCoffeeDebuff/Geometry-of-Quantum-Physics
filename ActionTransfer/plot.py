"""Optional figure for the note, drawn only from integrated data (matplotlib)."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

directory = Path(__file__).resolve().parent
def read(name):
    return np.genfromtxt(directory/name, delimiter=',', names=True, dtype=None, encoding='utf8')


phase = read('cycles.csv')
bias = read('offsets.csv')
colors = ['#12665F', '#C04A28']
ink = '#172E3B'
mpl.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'text.color': ink, 'axes.labelcolor': ink,
                     'xtick.color': ink, 'ytick.color': ink})
fig = plt.figure(figsize=(12.5, 5.45), facecolor='#FBFAF6')
fig.text(.064, .903, 'What stays fixed when the coupling changes?', size=21, weight=650)
fig.text(.064, .832, 'Classical simulation    /    Action gained by mode B, measured in units of the mediator action N',
         color='#465D68', size=11)
for i in range(2):
    x = [.065, .554][i]
    ax = fig.add_axes([x, .260, .388, .418], facecolor='none')
    for name, spine in ax.spines.items():
        spine.set_visible(name == 'bottom')
        spine.set_color('#A9B8BA')
    ax.grid(axis='y', lw=.8, color='#D0DAD8')
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=7)
    if i == 0:
        ax.set_title('Individual cycles at the same winding', loc='left', weight=650, pad=15, fontsize=12.4)
        for j, name in enumerate(['one', 'scalar']):
            group = phase[phase['case'] == name]
            arr = group['change_B']
            ax.plot(np.arange(len(arr)+1)/len(arr), np.r_[arr, arr[0]],
                    lw=2.6, color=colors[j], label=['Original', 'Extra common phase'][j])
        ax.set_xlim(0, 1)
        ax.set_ylim(.52, 1.48)
        ax.set_yticks([.6, .8, 1., 1.2, 1.4])
        ax.set_xticks([0,.25,.5,.75,1.], ['0', 'π/2', 'π', '3π/2', '2π'])
        ax.set_xlabel('Initial phase difference', labelpad=9)
    else:
        ax.set_title('Average across initial phases', loc='left', weight=650, pad=15, fontsize=12.4)
        for j, eta in enumerate([0., .2]):
            group = bias[bias['smoothing'] == eta]
            ax.plot(group['bias'], group['mean_B'], ls='none' if j == 0 else '-',
                    lw=1.6, marker='o', markersize=[5,3][j], color=colors[j],
                    label=['Exact return', 'Smoothed coupling'][j], zorder=3-j)
        ax.axvline(1., color='#879699', zorder=0, lw=1, ls='--')
        ax.set_xlim(-.015, 2.015)
        ax.set_ylim(-.06, 1.06)
        ax.set_yticks([0,.25,.5,.75,1.])
        ax.set_xticks([0, .5, 1., 1.5, 2.])
        ax.set_xlabel('Continuous bias r', labelpad=9)
    ax.legend(loc='upper center', bbox_to_anchor=(.5,-.295), frameon=False,
              ncol=2, fontsize=10, handlelength=2.2, columnspacing=1.45)
fig.savefig(directory/'transfer.png', dpi=144, metadata={'Software':'Matplotlib'})
