"""Reproduce routing.png after check.py. Requires Matplotlib."""
import csv
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from check import HERE, evolve, points


def figure(curves):
    with (HERE / 'sweeps.csv').open() as file:
        rows = [r for r in csv.DictReader(file)
                if r['samples']=='16384' and r['power']=='1']
    ink, grey = '#142f45', '#475d6c'
    blue, green, orange = '#154e89', '#00766b', '#b24914'
    fig, axes = plt.subplots(1,2,figsize=(12.2,5.65))
    fig.subplots_adjust(left=.085,right=.979,bottom=.255,top=.735,wspace=.26)
    fig.text(.037,.92,'Slow sweeps concentrate the transfer in one channel',
             color=ink,weight='bold',fontsize=19)
    fig.text(.038,.854,'Classical model   /   Equal link strengths   /   T measures the duration of the forward sweep',
             color=grey,fontsize=11.5)
    for ax in axes:
        ax.set_ylim(-.04,1.04)
        ax.yaxis.set_major_formatter(PercentFormatter(1,0))
        ax.spines[:].set_visible(False)
        ax.tick_params(axis='both',length=0,pad=7,colors=grey,labelsize=10.5)
        ax.grid(axis='y',color='#dbe2e7')
        ax.set_axisbelow(True)
    ax = axes[0]
    ax.set_title('Action received by channel 1  ·  70/30 inputs',loc='left',
                 color=ink,fontsize=12,weight='bold',pad=10)
    ax.set_xlim(.44,.96)
    ax.set_xticks([.5,.6,.7,.8,.9])
    ax.set_xlabel('Initial residual share in channel 1',color=grey,fontsize=11,labelpad=9)
    ax.axvline(.7,color=grey,lw=1.3,ls=':')
    ax.text(.71,.8,'Tie at 0.70',color=grey,fontsize=10)
    for t,col,style in [(32,orange,'--'),(128,green,'-.'),(2048,blue,'-')]:
        ax.plot(curves['x'],curves[f'T{t}'],style,lw=2.25,label=f'T = {t:,}',color=col)
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.234),frameon=False,
              ncol=3,fontsize=10,columnspacing=1.25,labelcolor=ink)
    ax = axes[1]
    ax.set_title('Action in the closest channel  ·  60/30/10 inputs',
                 loc='left',color=ink,fontsize=12,weight='bold',pad=10)
    t = np.arange(len(rows))
    ax.set_xticks(t, [f"{int(r['T']):,}" for r in rows])
    ax.set_xlabel('Sweep duration T',color=grey,fontsize=11,labelpad=9)
    ax.set_xlim(-.38,3.38)
    for name, col, style, label in [
        ('correct_action',blue,'o-','Mean share of action'),
        ('frac_at_least_99',orange,'s--','Trials delivering ≥99%')]:
        vals = [float(r[name]) for r in rows]
        ax.plot(t,vals,style,lw=2.3,color=col,label=label,ms=7)
    ax.annotate('95.7%',xy=(3,.957),xytext=(2.85,.741),color=orange,ha='center',
                arrowprops=dict(arrowstyle='-',color=orange),fontsize=11)
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.234),frameon=False,
              ncol=2,labelcolor=ink,columnspacing=1.25,fontsize=10)
    fig.text(.038,.038,'The 99% cutoff is a diagnostic applied after integration. The equations transfer continuous amounts.',
             color=grey,fontsize=10.5)
    fig.savefig(HERE / 'routing.png',dpi=155,facecolor='white')


if __name__ == '__main__':
    x = points(2,6400)
    curves = {f'T{t}':evolve(x,np.array([.7,.3]),t)[:,1] for t in (32,128,2048)}
    figure(dict(x=x[:,0],**curves))
