"""49Y. What a fixed outcome weighting gains over agreement alone."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,blue,orange,green,read
style(plt)
fig,a=plt.subplots(figsize=(9.8,4.4),layout="constrained")
r=read("fivescores-data")[:3]
x=np.arange(len(r))
for i,(key,c,title) in enumerate([("triple",blue,"Three matching"),("matching",orange,"Two or three matching"),("weighted",green,"All records weighted")]):
    a.bar(x+(i-1)*.24,[float(v[key]) for v in r],width=.23,color=c,label=title)
a.axhline(0,c="black",lw=.8)
a.axhspan(0,.010,color="black",alpha=.08)
a.set(xticks=x,xticklabels=["80%","90%","98%"],xlabel="Registration probability per reader",
      ylabel="Expected excess above the classical limit",ylim=(-.133,.081))
a.set_title("A partial record can recover a lost distinction",weight="bold",fontsize=13)
a.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"fivescores.png",dpi=180)
