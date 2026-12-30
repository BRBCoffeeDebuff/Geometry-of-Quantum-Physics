"""47S. A shared ruler and the cost of trying to read nearly equal sums."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,gray,orange,green,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.4),layout="constrained")
rows=read("alltotals-pairs")
y=[float(r["total"]) for r in rows if r["index"]=="3"]
x=np.linspace(152.25,153.5,501)
for i,t in enumerate(y):
    a.plot(x,np.exp(-.5*((x-t)/.2)**2)/(.2*np.sqrt(2*np.pi)),
           color=orange if i in [0,9] else blue,alpha=1 if i in [0,9] else .45,lw=1.5)
    a.scatter([t],[0],color=gray,s=14)
a.set_title("Ten different sums crowd the dial",weight="bold",fontsize=13)
a.set(xlabel="Reading in pointer units",ylabel="Density with a known starting point",ylim=(-.05,2.15))
a.ticklabel_format(useOffset=False)
sel=[r for r in rows if r["j"]=="0"]
b.axhline(10,ls=":",color=gray,lw=1.2)
b.semilogx([float(r["total"]) for r in sel],[100*float(r["ceiling"]) for r in sel],
           "o-",color=blue,ms=6,lw=2)
b.scatter([153.],[100*float(sel[3]["ceiling"])],color=orange,zorder=4,s=46)
b.text(260,17,"Ten sums at left",color=orange)
b.text(12,5,"Random guessing",color=gray)
b.set(ylim=(0,80),xlabel="Reference total for each set of ten (log scale)",
      ylabel="Upper limit on correct labels (%)")
b.set_title("Larger combinations can hide the step",weight="bold",fontsize=13)
fig.savefig(ROOT/"alltotals.png",dpi=180)
