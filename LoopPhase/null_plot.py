"""29F. One experiment read twice and where the cost comparison reverses."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, ink, blue, green, gray, orange

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(12.3,4.9),gridspec_kw={"width_ratios":[1.,1.2]})
fig.subplots_adjust(left=.146,right=.978,top=.735,bottom=.175,wspace=.36)
fig.text(.034,.91,"A dark output can save measurements",size=19,weight="bold",color=ink)
fig.text(.034,.833,"Two power readings bound the next test. The saving disappears when the count bias grows.",color=gray)
ref = read("null-data")[0]
x = np.array([float(ref["last"]),float(ref["port0"])])*100
a.barh([0,1],x,color=[blue,green],height=.42)
for i,y in enumerate(x):
    a.text(y+.065,i,f"{y:.3f}%",va="center",weight="bold")
a.set(xlim=(0,4.13),ylim=(-.57,1.62),xlabel="Power in the monitored port  (%)")
a.set_yticks([0,1],["Last arm alone","Four arms open"])
a.text(1.83,.58,"Ratio = 4.59%",ha="center",va="center",weight="bold",color=green)
a.set_xticks(range(5))
rows = read("null-summary")[:4]
for name,color,title in [("direct",green,"Four arms"),("best_pair",orange,"Two arms")]:
    xx = np.array([float(v["bias"]) for v in rows])*1.e6
    yy = np.array([int(v[name]) for v in rows])/1.e6
    b.plot(xx,yy,color=color,label=title,lw=2.4,marker="o")
    b.text(50,yy[1]*1.3,ha="center",s=f"{yy[1]:.2f} M",color=color,weight="bold")
b.set(xlabel="Allowed absolute hit-rate error  (parts per million)",ylabel="Launches  (millions, log scale)",
      yscale="log",xticks=xx,xlim=(-6,156),ylim=(.75,65))
b.set_yticks([1,2,5,10,20,50],[1,2,5,10,20,50])
b.legend(loc="upper left",frameon=False,fontsize=10,ncol=2)
b.grid(axis="y",alpha=.16)
fig.savefig(ROOT/"null.png",dpi=180)
