"""48P. Alternating time groups break an ambiguity in total numbers."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green,ink
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.55),layout="constrained")
a.axis("off")
a.set(xlim=(-.65,4.85),ylim=(-.65,2.35))
for i in range(4):
    a.text(i+.5,1.83,str(i+1),ha='center',va='center',color='white',
           bbox=dict(boxstyle='circle,pad=.44',fc=ink,ec='none'))
    for t in [i,i+1]:
        a.annotate('',xy=(t,.48),xytext=(i+.5,1.61),arrowprops=dict(arrowstyle='->',lw=1.8,
                   color=(blue,green)[t%2]))
for t in range(5):
    c=(blue,green)[t%2]
    a.text(t,.25,str(t+1),ha='center',va='center',color='white',
           bbox=dict(boxstyle='circle,pad=.48',fc=c,ec='none'))
    a.text(t,-.15,['Odd','Even'][t%2],color=c,ha='center',weight='bold')
a.text(2,2.21,'Four possible input times',ha='center')
a.text(2,-.57,'Five exit times, including both ends',ha='center')
a.set_title("Every input reaches both groups",weight='bold',pad=13)
t=read("paritytime-data")
for j,idx,c,name in [(0,0,blue,'No singles'),(1,-1,green,'40% singles')]:
    vals=[100*float(t[idx][k]) for k in ('p0','p1','p2','opposite')]
    bars=b.bar(np.arange(4)+.18*(2*j-1),vals,width=.36,color=c,label=name)
    b.bar_label(bars,fmt='%g',padding=3,fontsize=9,color=c)
b.set_xticks(range(4),['Zero','One','Two','One of each\ntime group'])
b.set(ylabel='Launches (%)',ylim=(0,58))
b.set_title('Counts at the exit before loss',weight='bold',pad=13)
b.legend(frameon=False,loc='upper right',fontsize=9)
fig.savefig(ROOT/"paritytime.png",dpi=180)
