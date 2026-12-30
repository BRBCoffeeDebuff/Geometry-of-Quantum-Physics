"""50J. A shared average does not fix directional performance."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray
style(plt)
data=read("freecurves-axes")
def v(k):
    return np.array([float(r[k]) for r in data])
fig,(a,b)=plt.subplots(1,2,figsize=(9.6,4.1),layout="constrained")
a.plot(v("d"),v("strong"),color=blue,lw=2,label="Strong axis")
a.plot(v("d"),v("weak"),color=orange,lw=2,label="Weak axis")
a.axhline(.625,c=gray,ls=":",label="Average")
a.set(ylabel="Single-reader contrast",ylim=(.44,.81))
a.legend(frameon=False,fontsize=9,loc="upper left")
a.set_title("More contrast in one direction",weight="bold",fontsize=12)
b.plot(v("d"),128*v("opposite"),c=blue,lw=2)
b.axhline(0,c=gray,ls=":")
b.set(ylabel="All-plus records per 128 opposite inputs",ylim=(-.28,1.1))
b.set_title("A zero stops further change",weight="bold",fontsize=12)
for ax in (a,b):
    ax.set(xlim=(0,.30),xlabel="Departure from equal pair strength")
    ax.axvspan(.25,.31,color=orange,alpha=.12)
    ax.axvline(.25,color=orange,ls=":")
fig.savefig(ROOT/"freecurves.png",dpi=180)
