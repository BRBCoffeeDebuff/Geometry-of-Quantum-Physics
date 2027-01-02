"""52W. A minimum at the wrong absolute charge."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,green,blue,orange,gray,style
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
rows=read("zerocost-data")
for j,c in [(1,blue),(2,orange),(3,gray)]:
    r=[i for i in rows if int(i["spin"])==j]
    a.plot([2*float(i["half_total"]) for i in r],[float(i["energy"]) for i in r],label=f"Spin {j}",color=c)
a.scatter([2,0],[2,4/3],s=46,c=[green,orange],zorder=3)
a.annotate("Ordinary pair",(2,2),xytext=(2.1,1.15),color=green,ha="center")
a.annotate("Minimum",(0,4/3),xytext=(-2.2,1.37),color=orange,ha="center")
a.set(title="What the two surfaces cost",xlabel="Sum of both orders",ylabel="Mean total boundary energy",ylim=(.85,4.25))
a.legend(ncol=3,loc="upper center",fontsize=9,framealpha=.98)
t=np.linspace(0,1,401)
b.plot(t,np.cos(2*np.pi*t)**2*100,color=green,label="Ordinary pair (2, 0)")
b.axhline(100,color=orange,label="Minimum (1, −1)")
b.axvline(.25,color=gray,ls="--",lw=1)
b.set(title="What an outside reference sees",xlabel="Common phase (turns)",ylabel="Bright results (%)",ylim=(-3,107))
b.legend(loc="lower center",fontsize=9.5,framealpha=.97)
fig.savefig(ROOT/"zerocost.png",dpi=180)
