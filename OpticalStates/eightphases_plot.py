"""46H. One common phase, continuous or discrete."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,gray,green,blue,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.85))
d=read("eightphases-gap")
x=[float(r['t']) for r in d]
for k,col,lab in [('first',green,'One excitation'),('rival',orange,'Best orthogonal competitor')]:
    a.plot(x,[100*float(r[k]) for r in d],color=col,lw=2.4,label=lab)
a.axvline(np.sqrt(2),ls=":",c=gray,lw=1.2)
a.annotate("Largest gap",xy=(np.sqrt(2),29),xytext=(1.65,44),
       arrowprops=dict(arrowstyle="->",color=gray),c=gray)
a.set(xlim=(.5,2.5),ylim=(12,65),xlabel="Squared reference amplitude",ylabel="Quiet probability (%)")
a.legend(frameon=False,loc="upper right",fontsize=10)
a.set_title("Sampling the entire phase circle",fontsize=12,weight="bold",loc="left")
q=read("eightphases-data")
m=[int(r['phases']) for r in q]
b.semilogy(m,[float(r['deficit']) for r in q],marker='o',lw=2,color=blue)
b.set(xticks=m,ylim=(1.e-8,3),xlabel="Number of equally spaced phases",ylabel="Largest hidden fraction outside the target")
b.set_yticks([1,.01,.0001,1.e-6,1.e-8],["100%","1%","0.01%","0.0001%","0.000001%"])
b.set_title("Matching every tested probability",fontsize=12,weight="bold",loc="left")
b.annotate("Eight phases\nallow 0.0213%",xy=(8,.000213),xytext=(8.1,.065),
           arrowprops=dict(arrowstyle="->",color=gray),c=gray)
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"eightphases.png",dpi=180)
