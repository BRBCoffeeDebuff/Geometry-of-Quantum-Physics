"""52S. The one-sided duration criterion."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,blue,green,orange,gray,style
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),layout="constrained")
s=np.linspace(0,5,501)
a.plot(s,100*np.pi/10*np.sin(np.pi*s/5),color=green)
a.fill_between(s,0,100*np.pi/10*np.sin(np.pi*s/5),color=green,alpha=.12)
a.set(xlabel="Common phase (turns)",ylabel="Density (% per turn)",ylim=(0,36),title="Random turns for a ±0.1 test")
rows=read("clockwindow-data")[:601]
x=np.array([float(r["x"]) for r in rows])
for k,c,l in [("flat",blue,"Uniform"),("short",orange,"10% shorter"),("ideal",green,"Sine law")]:
    b.plot(2+.1*x,[float(r[k]) for r in rows],color=c,label=l)
b.axvspan(1.9,2.1,color=green,alpha=.09)
b.axhline(0,c=gray,lw=.8)
b.set(xlabel="Total phase order",ylabel="Normalized response",title="Where the three clocks give positive scores")
b.legend(frameon=False,loc="upper right",fontsize=9.5)
fig.savefig(ROOT/"clockwindow.png",dpi=180)
