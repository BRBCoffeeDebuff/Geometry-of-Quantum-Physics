"""30D. Matched spectral weight and an artificial line."""
from common import ROOT,read,style,blue,green,orange
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.55))
g=[t for t in read("bands-data") if t["N"]=="3" and t["b"]=="0.4"
   and abs(float(t["delay"])-np.pi)<1.e-8]
x=[float(t["w"])/.4 for t in g]
for key,c,marker,label in [("correct",blue,"o","Best correct, errors allowed"),
                           ("unambiguous",green,"s","No wrong reports")]:
    a.plot(x,[float(t[key]) for t in g],color=c,lw=2,marker=marker,label=label)
a.set(xlim=(-.02,1.25),ylim=(-.018,1.04),ylabel="Correct labels per launch",
      xlabel="Available output width / input bandwidth")
a.set_title("What can the receiver keep?",loc="left",fontweight="bold",pad=12)
a.legend(frameon=False,loc="upper left",fontsize=10)
g=[t for t in read("bands-grid") if t["ratio"]=="0" and int(t["cells"])<1026]
for v,c,marker,label in [(1,orange,"o","Includes resonance"),(0,blue,"s","Misses resonance")]:
    p=[t for t in g if int(t["cells"])%2==v]
    b.semilogx([int(t["cells"]) for t in p],[float(t["artificial_score"]) for t in p],
               color=c,lw=2,marker=marker,label=label)
b.set(ylim=(-.004,.101),xlabel="Cells per band",ylabel="Apparent correct fraction")
b.legend(frameon=False,loc="upper right",fontsize=10)
b.set_title("A false signal from discretization",loc="left",fontweight="bold",pad=12)
fig.subplots_adjust(wspace=.28,left=.075,bottom=.17,top=.86,right=.98)
fig.savefig(ROOT/"bands.png",dpi=180)
