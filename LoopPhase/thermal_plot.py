"""29G. Identical cold populations, different warm labels and two imitations."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, ink, blue, green, gray, orange
from thermal import R, sharp_lower

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(12.4,5.15),gridspec_kw={"width_ratios":[1.26,1.]})
fig.subplots_adjust(left=.149,right=.957,top=.735,bottom=.18,wspace=.34)
fig.text(.032,.914,"What warming can reveal about an energy step",size=19,weight="bold",color=ink)
fig.text(.032,.834,"Every model starts half empty. Two pairs remain indistinguishable if we read only the clock.",color=gray)
rows = {r["model"]:r for r in read("thermal-data")}
models = ["sharp","late","split","drift"]
labs = ["Fixed energy","Noisy later report","Split energies","Drifting clock"]
for j,mode in enumerate(models):
    r = rows[mode]
    x = 100*float(r["warm_empty"])
    c = green if j<2 else orange
    a.plot([x,50],[j,j],color=c,lw=2.4,alpha=.6)
    a.scatter([x],[j],s=56,color=c,zorder=3)
    a.scatter([50],[j],s=52,color="white",edgecolor=gray,zorder=3,lw=1.8)
    a.text(x-1.1,j,f"{x:.2f}%",ha="right",va="center",color=c,weight="bold")
a.set_yticks(range(4),labs)
a.set(xlim=(8,54),ylim=(3.6,-.7),xticks=[10,20,30,40,50],xlabel="Empty readings  (%)")
a.text(50,-.49,"Cold",ha="center",color=gray)
a.text(20,-.49,"Warm",ha="center",color=gray)
a.spines["left"].set_visible(False)
a.tick_params(axis="y",length=0)
frac=np.linspace(0,1,401)
lower=np.array([sharp_lower(R,p) for p in frac])
b.fill_between(100*frac,lower,1.29,color=blue,alpha=.09)
b.plot(100*frac,lower,color=blue,lw=2.75)
b.scatter([0,50,100], [1.,sharp_lower(R,.5),1.25],color=[green,blue,orange],s=44,zorder=3)
b.text(23,1.205,"Allowed",color=blue,weight="bold")
b.text(75,1.054,"Excluded",color=gray,weight="bold",ha="center")
b.text(6,1.256,"With an exact mean and zero",color=ink,size=10)
b.set(xlim=(-3,103),ylim=(.985,1.29),ylabel="Thermal score",xlabel="Nonempty cases off by at least half a step  (%)")
b.grid(axis="y",alpha=.13)
fig.savefig(ROOT/"thermal.png",dpi=180)
