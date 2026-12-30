"""48X. Compare superficially adequate scores beyond the optimization rows."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.65),layout="constrained")
for key,c,label in [('failed',orange,'Failed six-setting fit'),('profile',blue,'Certified three settings')]:
    r=read('nocap-'+key)
    a.plot([int(t['n']) for t in r],[100*float(t['error']) for t in r],color=c,label=label,lw=2)
a.axvspan(0,42,alpha=.08,color=blue)
a.text(21,5,'Fitted\nrange',ha='center')
a.set(xlabel="Incoming number",ylabel="Worst bias bound (percentage points)",xlim=(0,210),ylim=(0,10))
a.set_title("Look beyond the fitted counts",weight='bold',pad=10)
a.legend(frameon=False,fontsize=9)
for r,c in [(.25,blue),(.5,orange),(.75,green)]:
    t=[q for q in read("nocap-score") if float(q["rho"])==r]
    b.plot(range(14),[int(q["numerator"])/1e7 for q in t]+[0],color=c,label=f'{r:.2f}',marker='o',lw=1.7)
b.set(xticks=[0,2,4,6,8,10,12,13],xticklabels=['0','2','4','6','8','10','12','13+'],
      xlabel='Registered count',ylabel='Coefficient on its frequency')
b.set_title("A finite score with an overflow bin",weight="bold",pad=10)
b.legend(frameon=False,ncols=3,fontsize=9,loc='upper right',title="Visibility factor")
b.set_ylim(-26,35)
fig.savefig(ROOT/"nocap.png",dpi=180)
