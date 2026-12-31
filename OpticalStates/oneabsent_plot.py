"""46C. Missing one photon is exact and can be a fragile diagnostic."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.75))
x=np.linspace(0,.52,300)
a.plot(x,.25*x+x*x/8,c=orange,lw=2.6,label="Independent mixture")
a.plot(x,x*x/8,c=blue,lw=2.6,label="Pure superposition")
for name,col in [("independent",orange),("pure",blue)]:
    rows=[r for r in read("oneabsent-output") if r["case"]==name and float(r["tap"])<.52]
    a.scatter([float(r["tap"]) for r in rows],[float(r["event"]) for r in rows],s=34,c=col)
a.axvline(.4,color=gray,ls=":",lw=1.3)
a.text(.377,.151,"40% tap",fontsize=10,c=gray,ha="right")
a.set(xlim=(0,.52),ylim=(-.005,.17),xlabel="Power fraction sent to the tap",
      ylabel="Chance of tap click and quiet main arm")
a.legend(frameon=False,fontsize=9.8,loc="upper left")
a.set_title("Only pairs contribute to the blue curve",loc="left",weight="bold",fontsize=12)
t=np.linspace(0,6,501)
b.plot(t,.5*(1-np.exp(-4*t)),c=orange,lw=2.6,label="Impurity of each input")
b.plot(t,t*np.exp(-2*t),c=blue,lw=2.6,label="One count in the difference")
for key,col in [("impurity",orange),("first",blue)]:
    rows=[r for r in read("oneabsent-weak") if r["tap"]=="0.4" and float(r["t"])<=6]
    b.scatter([float(r["t"]) for r in rows],[float(r[key]) for r in rows],s=30,c=col)
b.set(xlim=(0,6),ylim=(-.015,.58),xlabel="Strength of each wave in a random ± mixture",ylabel="Impurity or probability")
b.legend(frameon=False,fontsize=9.8,loc="center right")
b.set_title("A tiny slope can conceal a large mixture",loc="left",weight="bold",fontsize=12)
for ax in (a,b):
    ax.grid(alpha=.13)
fig.tight_layout(pad=1.35,w_pad=2)
fig.savefig(ROOT/"oneabsent.png",dpi=180)
