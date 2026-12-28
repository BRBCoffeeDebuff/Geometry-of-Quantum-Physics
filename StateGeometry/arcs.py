"""Check the follow-up speed diagnostic. Illustrate how returns miss hidden cycles."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from orbits import direct, write

ROOT = Path(__file__).resolve().parent


def read(file):
    with (ROOT/file).open() as f:
        return list(csv.DictReader(f))


def speed_test():
    rows = []
    for r in read('arcs.csv'):
        t,u,a,b,c,length = [float(r[k]) for k in ['t','u','a','b','c','length']]
        diff = abs(a/t-b/u)
        slack = abs(a+b-c)
        if r['case']=='fast_balanced':
            assert slack<1e-10 and diff>.1 and length>30.
        if r['case'] in ['unequal_balanced','short_balanced']:
            assert max(slack,diff,abs(length-c))<1e-10
        if r['case']=='equal_alias':
            assert max(slack,diff)<1e-10 and length>4.
        rows.append([r['case'],slack,diff,length-c])
    write('rates.csv','case additivity_error speed_mismatch excess_length',rows)


def plot():
    blue, red, gray = '#076568','#b74320','#344763'
    fig, axs = plt.subplots(1,3,figsize=(13.8,4.6))
    for ax in axs:
        ax.spines[['top','right']].set_visible(False)
        ax.grid(axis='y',color=gray,alpha=.17)
        ax.tick_params(colors=gray)
        ax.set_axisbelow(True)

    ax=axs[0]
    x=np.linspace(0.,2.,401)
    p = direct(np.diag([0.,1.]), np.sqrt([.75,.25]),x*np.pi/3)
    a=np.arccos(np.sqrt(p[200]))
    arc=np.cos(a*x)**2
    ax.plot(x,p,color=blue,lw=2.4,label='Ordinary wave')
    ax.plot(x,arc,'--',color=red,lw=2,label='Shortest, fit at step 1')
    for data,color in [(p,blue),(arc,red)]:
        ax.scatter([1.,2.],data[[200,400]],color=color,s=27,zorder=3)
    ax.annotate('43.75%',(2,p[-1]),xytext=(1.67,.705),color=blue,fontsize=10,
                arrowprops=dict(arrowstyle='-',color=blue))
    ax.annotate('39.06%',(2,arc[-1]),xytext=(1.01,.383),color=red,fontsize=10,
                arrowprops=dict(arrowstyle='-',color=red))
    ax.set(xlabel='Equal time steps',ylabel='Return probability',ylim=(.32,1.04),
           xticks=[0,.5,1,1.5,2],title='A 75/25 split misses the shortcut')
    ax.legend(loc='lower left',bbox_to_anchor=(-.02,.13),frameon=False,fontsize=9)

    ax=axs[1]
    slow=direct(np.diag([0.,1.]),np.sqrt([.5,.5]),x)
    alias=direct(np.diag([0.,1.,2*np.pi]),np.sqrt([.25,.5,.25]),x)
    assert np.max(abs(slow[::200]-alias[::200]))<1e-10
    ax.plot(x,slow,color=blue,lw=2.4,label='Two frequencies')
    ax.plot(x,alias,'--',color=red,lw=2,label='Three frequencies')
    ax.scatter([0.,1.,2.],slow[::200],s=42,color=gray,zorder=3)
    ax.set(xlabel='Time in clock units',ylabel='Return probability',ylim=(-.05,1.05),
           xticks=[0,.5,1,1.5,2],title='Three samples can agree exactly')
    ax.legend(loc="lower left",frameon=False,fontsize=9,bbox_to_anchor=(0,.025))

    ax=axs[2]
    wrap=read('wrapping.csv')
    lengths=[float(r['length']) for r in wrap]
    error=[float(r['max_return_error']) for r in wrap]
    ax.loglog(lengths,error,'o-',color=blue,lw=1.8,ms=5)
    ax.axhline(1e-3,ls='--',color=red,lw=1.3)
    ax.text(6.,.00135,'0.1 percentage point',color=red,fontsize=9)
    ax.set(xlabel='Actual path length (radians)',ylabel='Largest return error',
           title='Uneven samples can agree closely',ylim=(1e-4,.66))
    fig.subplots_adjust(left=.056,right=.982,bottom=.19,top=.84,wspace=.36)
    fig.savefig(ROOT/'arcs.png',dpi=155,facecolor='white')
    plt.close(fig)


if __name__=='__main__':
    speed_test()
    plot()
