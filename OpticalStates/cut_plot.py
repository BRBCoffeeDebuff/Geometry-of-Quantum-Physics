"""37U. Deadline and scale dependence."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
d=read("cut-data")
t,a,c,y=[np.array([float(r[key]) for r in d]) for key in ("time","bank","scalar","full")]
fig,(p,q)=plt.subplots(1,2,figsize=(10.8,4.4),layout="constrained",width_ratios=[1.55,1])
p.axhline(1,color=gray,ls=":",lw=1.2)
p.axvline(2,color=gray,ls=":",lw=1.2)
p.fill_between(t,a/y,c/y,color="#f5ebda")
p.plot(t,c/y,color=blue,lw=2.6,label="Square the combined signal")
p.plot(t,a/y,color=orange,lw=2.6,label="Add the separate squares")
p.set(xlim=(0,5),ylim=(0,1.08),ylabel="Fraction of total action recorded",xlabel="Time in units of one lobe")
p.legend(loc="lower right",frameon=False)
p.text(2.1,.57,"Input ends",color=gray)
p.set_title("Same total, different arrival times",loc="left",pad=14)
q.barh([1,0],[1,2/np.pi],height=.45,color=[green,blue])
q.set(xlim=(0,1.08),ylim=(-.65,1.65),yticks=[],xlabel="Fraction of the signed pairing")
q.text(0,1.32,"Optical reference",color=green)
q.text(0,.32,"Even and odd cut readings",color=blue)
for k,l in enumerate([2/np.pi,1]):
    q.text(l-.035,k,f"{l:.1%}",ha="right",va="center",color="white",weight="bold")
q.set_title("The phase falls short",loc="left",pad=14)
fig.savefig(ROOT/"cut.png",dpi=180)
