"""50X. Compare the shape penalty and the measured error."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray
import numpy as np

style(plt)
data=read("signspace-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.25),layout="constrained",gridspec_kw={"width_ratios":[.9,1.4]})
for i in range(3):
    x,y=np.cos(2*np.pi*i/3),np.sin(2*np.pi*i/3)
    a.arrow(0,0,x,y,length_includes_head=True,head_width=.075,color=blue,width=.009)
    a.text(1.12*x,1.12*y,"ABC"[i],ha="center",va="center")
a.add_artist(plt.Circle((0,0),1,color="#e8eff4",fill=False,lw=2))
a.set(xlim=(-1.25,1.25),ylim=(-1.22,1.22),aspect="equal",title="Three arrows sum to zero")
a.text(0,-1.22,"Three signs cannot.",ha="center",va="top",color=orange)
a.axis("off")
b.barh([d["case"] for d in data],[float(d["error"])*100 for d in data],color=[orange if d["real_only_feasible"]!=d["feasible"] else green for d in data])
b.invert_yaxis()
b.set(title="Smallest error before learning the axis",xlabel="Wrong sign (%)")
b.text(.98,.04,"Orange needs the phase",transform=b.transAxes,ha="right",color=orange,fontsize=9)
fig.savefig(ROOT/"signspace.png",dpi=180)
