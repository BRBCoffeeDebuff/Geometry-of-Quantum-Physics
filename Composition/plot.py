"""Visualize the preselected action contrast and the duration controls."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

root=Path(__file__).resolve().parent
with (root/'contrast.csv').open() as f:
    rows=list(csv.DictReader(f))
with (root/'enclosure.csv').open() as f:
    checks=list(csv.DictReader(f))

plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.labelcolor':'#344763','text.color':'#263a4b',
                     'xtick.color':'#344763','ytick.color':'#344763'})
fig,axes=plt.subplots(1,3,figsize=(13.6,4.35),gridspec_kw={'width_ratios':[1.04,1,1.2]})
blue,orange,ink='#076568','#b74320','#344763'
ax=axes[0]
ax.set_xlim(-.1,4.75)
ax.set_ylim(-.25,3.55)
for i,p in enumerate([.5,.9]):
    offset=i*2.55
    ax.text(offset+1,3.09,'50 / 50' if not i else '90 / 10',ha='center',weight='bold',fontsize=12)
    for j in range(2):
        for k,fraction in enumerate((p/2,(1-p)/2)):
            y=1.8-j*1.03
            ax.add_patch(plt.Rectangle((offset+k,y),.96,.96,color=blue,alpha=.07+fraction*1.9))
            ax.text(offset+k+.48,y+.48,f'{fraction:.2f}',color='white' if fraction>.4 else "#142938",ha='center',va='center')
    ax.text(offset+1,.37,'Each row = 0.50',ha='center',fontsize=10)
ax.text(2.25,-.08,'Rows are Alice’s two outcomes',ha='center',color=ink)
ax.axis('off')
ax.set_title('Bob changes his analyzer',pad=14)

ax=axes[1]
for i,row in enumerate(checks):
    val=float(row['estimate'])*100
    ax.errorbar(i,val,yerr=.01,color=[blue,orange][i],capsize=10,marker='o',ms=5,lw=1.6)
    ax.text(i,val+.089,f'{val:.3f}%',ha='center',color=[blue,orange][i],weight='bold')
ax.set_xticks([0,1],['50 / 50','90 / 10'])
ax.set(xlim=(-.4,1.4),ylim=(47.6,48.96),xlabel='Bob’s setting',ylabel='Action at Alice’s + port (% of N)')
ax.grid(axis='y',alpha=.24)
ax.set_title('Mean at the turn, T = 8',pad=14)
ax.annotate('',xy=(.5,100*float(checks[0]['estimate'])),xytext=(.5,100*float(checks[1]['estimate'])),
            arrowprops={'arrowstyle':'<->','color':ink})
ax.text(.48,48.22,'0.722',ha='right',color=ink,fontsize=10)
ax.text(.52,48.22,'points',ha='left',color=ink,fontsize=10)

ax=axes[2]
d=[100*float(r['diff_plus']) for r in rows]
idx=np.arange(len(d))
ax.bar(idx,d,color=[blue if x>=0 else orange for x in d],width=.60)
ax.axhline(0,color=ink,lw=.9)
ax.set_xticks(idx,[r['T'] for r in rows])
ax.grid(axis='y',alpha=.2)
ax.set_axisbelow(True)
ax.set(xlabel='Sweep duration T',ylabel='Change in percentage points',ylim=(-1.21,2.83),xlim=(-.65,4.65))
for i,x in enumerate(d):
    ax.text(i,x+(.11 if x>=0 else -.24),f'{x:+.2f}',ha='center',fontsize=10)
ax.set_title('The effect can reverse',pad=14)
fig.subplots_adjust(bottom=.18,top=.84,left=.02,right=.987,wspace=.38)
fig.savefig(root/'remote.png',dpi=135,facecolor='white')
plt.close(fig)
