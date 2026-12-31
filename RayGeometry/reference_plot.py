"""A coherent reference and a bounded number superposition compared at equal mean."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.85))
fig.subplots_adjust(left=.082,right=.976,top=.78,bottom=.17,wspace=.32)
fig.text(.045,.92,"The cost of recognizing a shifted pulse",fontsize=17,weight="bold")
rows=[r for r in read("reference-data") if r["c"]=="(0.48-0.64j)"]
pairs=[("coherent","Coherent reference",blue),("sine","Sine amplitudes",green)]
a.set_title("Always accept the original pulse",loc="left",fontsize=12,pad=14)
x=np.linspace(0,24,200)
a.plot(x,np.exp(-1.04*x/(1+x)),color=orange,label="Difference port only")
a.plot(x,np.exp(-1.04+.68/(1+x)),color=blue,lw=2.2,label="Best coherent reference test")
a.axhline(np.exp(-1.04),color=gray,ls="--",label="Unlimited reference")
a.set(xlim=(0,24),ylim=(.31,1.025),xlabel="Mean reference number",ylabel="Chance of accepting shifted pulse")
a.legend(frameon=False,fontsize=10,loc="upper right")
a.annotate("0.405 at four",xy=(4,.405),xytext=(6,.59),color=blue,arrowprops=dict(arrowstyle="->",color=blue))
b.set_title("Change the number distribution",loc="left",fontsize=12,pad=14)
for case,lab,c in pairs:
    subset=[s for s in rows if s["reference"]==case and float(s["R"])>=1]
    b.loglog([float(s["R"]) for s in subset],[float(s["extra"]) for s in subset],
             "o-",lw=2,ms=3.6,color=c,label=lab)
b.axhline(.005,ls=":",lw=1.8,color=gray)
b.text(1.1,.0023,"0.005",color=gray,fontsize=10)
b.legend(loc="lower left",frameon=False,fontsize=10)
b.set(xlabel="Mean reference number",ylabel="Excess over the ideal match probability",ylim=(1e-6,.5))
for ax in (a,b): ax.grid(axis="y",alpha=.14)
fig.savefig(ROOT/"reference.png",dpi=180)
