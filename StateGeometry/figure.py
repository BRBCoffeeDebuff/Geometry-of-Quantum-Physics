"""Plot the matched analyzer and the two- and four-trial checks from the frozen scan."""
import csv
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from dial import CASES, path

ROOT = Path(__file__).resolve().parent
with (ROOT/'returns.csv').open() as f:
    rec = next(r for r in csv.DictReader(f) if r['clock']=='coprime')

blue, orange, gray = '#006e71', '#ad411d', '#344763'
fig, axes = plt.subplots(1, 3, figsize=(13, 4.3))
x = np.linspace(0, 1, 1001)
angle = x*2*np.pi
for ax in axes:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y', color='#718797', alpha=.2)
    ax.set_axisbelow(True)
    ax.tick_params(colors=gray)
for ax in axes[:2]:
    ax.set(xlim=(0,1), ylim=(-.03,1.06), xlabel='Dial turns', ylabel='Match probability',
           xticks=[0,.25,.5,.75,1], yticks=[0,.25,.5,.75,1])

def response(key, target):
    return .5 + .5*(path(CASES[key], angle) @ target)

ax = axes[0]
ax.set_title('One familiar fringe', fontsize=13, fontweight='bold', loc='left', pad=15)
ax.plot(x, response('copy',path(CASES['copy'],[0])[0]), color=blue,lw=2.8)
ax.plot(x, response('copy',np.array([1.,0.,-1.,0.])/np.sqrt(2)), color=orange,lw=2)
ax.text(.5, .55, 'Unreached direction',color=orange,ha='center',fontsize=10)
ax.text(.50, .90, 'Reference',color=blue,ha='center',fontsize=10)

ax = axes[1]
ax.set_title('Best reach in four coordinates', fontsize=13, fontweight='bold', loc='left', pad=15)
values = response('coprime',np.array([0.,0.,1.,0.]))
ax.axhline(values.max(),lw=1.3,ls='--',color=gray)
ax.plot(x,values,color=orange,lw=2.2)
ax.text(.5, values.max()+.05,'Best match   85.36%',ha='center',fontsize=10,color=gray)
ax.text(.5,.015,'One target, 5 and 7 turns',color=orange,fontsize=10,ha='center')

ax = axes[2]
ax.set_title('What repeated tests reveal', fontsize=13, fontweight='bold', loc='left',pad=15)
p = np.arange(2)
for i,(label,values,color) in enumerate([('One dial', [float(Fraction(rec['exact_second'])),
                                            float(Fraction(rec['exact_fourth']))],blue),
                                        ('Uniform sphere', [.25, .125],orange)]):
    ax.bar(p+(i-.5)*.4, values, width=.37,color=color,label=label)
    for j,val in enumerate(values):
        ax.text(j+(i-.5)*.4,val+.006,f"{val:.4f}",color=color,ha='center',fontsize=9.5)
ax.set(xticks=p,xticklabels=['Two trials','Four trials'],ylim=(0,.34),ylabel='Mean product of signs')
ax.legend(loc='upper center',ncol=2,frameon=False,fontsize=9,columnspacing=.9,handlelength=1.3)
fig.tight_layout(w_pad=1.5)
fig.savefig(ROOT/'dial.png',dpi=165)
