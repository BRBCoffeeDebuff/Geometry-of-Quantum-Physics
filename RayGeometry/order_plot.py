"""A log-periodic alternative and an arbitrarily sensitive two-tap test."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.95))
fig.subplots_adjust(left=.085,right=.965,bottom=.18,top=.78,wspace=.33)
fig.text(.05,.915,"When does changing the order expose a different rule?",fontsize=16,weight="bold")
a.set_title("A half tap misses this ripple",loc="left",fontsize=12,pad=15)
rows=read("order-periodic")
x=np.array([float(v["ordinary"]) for v in rows])
for k,l,c in (("periodic","Error in label probability",orange),("third","Order difference at ⅓",green),
              ("half","Order difference at ½",blue)):
    y=np.array([float(v[k]) for v in rows])
    if k=="periodic": y-=x
    a.plot(x,y*100,lw=2 if k!="half" else 1.5,color=c,label=l)
a.set(xlim=(.2,.8),ylim=(-2.45,3.95),ylabel="Difference in percentage points",xlabel="Input fraction in label 1")
a.legend(frameon=False,loc="upper center",ncol=2,fontsize=9.4,columnspacing=1)
b.set_title("Finer ripples evade both taps",loc="left",fontsize=12,pad=15)
rows=[r for r in read("order-near") if int(r["subdivisions"])==2048]
for k,label,c in (("witness","Error at one chosen input",orange),("uniform_cap","Upper bound on the ⅓ test",green)):
    b.loglog([float(r["k"]) for r in rows],[float(r[k]) for r in rows],"o-",lw=2,ms=4.5,color=c,label=label)
b.set(ylim=(1e-6,.1),ylabel="Absolute probability difference",xlabel="Ripples per doubling of intensity ratio")
b.legend(loc="lower left",frameon=False,fontsize=10)
for ax in (a,b): ax.grid(axis="y",alpha=.14)
fig.savefig(ROOT/"order.png",dpi=180)
