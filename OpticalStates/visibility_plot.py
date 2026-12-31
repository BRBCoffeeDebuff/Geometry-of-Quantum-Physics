"""48V. Matching the first fringe does not match a fourth-order count."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,read,ROOT,blue,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.45),layout="constrained")
data=read("visibility-clicks")
x=[float(t["overlap"]) for t in data]
for key,label,c in [('A','Marker, A',blue),('B','Marker, B',green),('randomized','Phase noise, both',orange)]:
    a.plot(x,[100*float(t[key]) for t in data],label=label,color=c,lw=2.3)
a.set(xlabel="One-photon visibility factor",ylabel="Exactly one at the exit (%)")
a.set_title("Same fringe, different counts",weight='bold',pad=11)
a.legend(frameon=False)
D=np.arange(1,17)
for count,label,c in [(2,'Total only',blue),(4,'Odd and even times',green)]:
    b.step(D,D//count+1,where='mid',lw=2.3,label=label,color=c)
b.set(xticks=[1,2,4,6,8,10,12,14,16],xlabel="Maximum photons per launch",ylabel="Distinct nonzero overlaps needed")
b.set_title("How much does a clock save?",weight='bold',pad=11)
b.legend(frameon=False)
fig.savefig(ROOT/"visibility.png",dpi=180)
