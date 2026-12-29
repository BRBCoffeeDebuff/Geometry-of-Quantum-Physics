"""38K. Two overlaps distinguish correlation from disturbance."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.65),layout="constrained")
data=read("meter-curve")
x,r,k,p=[np.array([float(t[v]) for t in data]) for v in ('d','real','skew','single')]
for ax in (a,b):
    ax.axvspan(2,3.01,color='#eff2f5')
    ax.set(xlim=(0,3),xlabel='Time between centers in window half-widths')
a.axhline(0,color=gray,lw=.85)
a.plot(x,k,color=orange,lw=2.5)
a.plot(x,r,color=blue,lw=2.5)
a.text(.8,.81,'Response to the other probe',fontsize=10,color=orange)
a.text(1.21,.27,'Vacuum correlation',color=blue)
a.annotate('',xy=(1.78,-.27),xytext=(1.88,.24),arrowprops={'arrowstyle':'->','color':blue})
a.set(ylim=(-.44,1.08),ylabel='Signed overlap')
a.set_title('Two ways the windows interact',loc='left',pad=14)
b.axhline(100*p[0],ls='--',color=gray,lw=1.5)
b.plot(x,100*p,color=green,lw=2.5)
b.scatter(1,100*p[80],c=orange,zorder=5)
b.text(.36,70.95,'First probe acting alone',color=gray)
b.annotate('Two probes at delay 1',xy=(1,100*p[80]),xytext=(1.26,66.38),
        color=orange,arrowprops={'arrowstyle':'->','color':orange})
b.text(2.12,69.25,'No shared\ntime',color=gray)
b.set(ylim=(65.9,71.65),ylabel='First probe back in its ground state (%)')
b.set_title('The first reading can change',loc='left',pad=14)
fig.savefig(ROOT/'meter.png',dpi=180)
