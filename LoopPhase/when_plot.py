"""A dim output limits the fraction of trials with an already perfect record."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,ink,blue,green,gray,orange
from when import walk,absorption
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.23),gridspec_kw={"width_ratios":[1,1.22]})
fig.subplots_adjust(left=.075,right=.968,wspace=.22,top=.684,bottom=.198)
fig.text(.034,.913,"How soon could a recorder know the exact time?",fontsize=17,weight="bold")
fig.text(.034,.833,"Eight possible times. Send one wave over all eight. Count every launch at the output opposite the source mode.",color=gray)
a.set_title("At four units of waiting time",weight="bold",loc="left",pad=12,fontsize=12)
p=walk(8,4)*100
a.bar(range(8),p,color=[blue]*4+[orange]+[blue]*3,width=.76)
a.set_xticks(range(8))
a.set_ylim(0,36)
a.set_ylabel("Output share (%)")
a.set_xlabel("Fourier output",labelpad=7)
a.annotate("1.373%",xy=(4,1.6),xytext=(4,11),ha="center",color=orange,weight="bold",
           arrowprops=dict(arrowstyle="->",color=orange))
a.text(3.95,28.5,"8 × 1.373%  ≈  10.98%",weight="bold",ha="center")
a.text(3.95,24.5,"ceiling on perfect labels",ha="center",color=gray,fontsize=10)
b.set_title("When an attempt is inconclusive",weight="bold",loc="left",pad=12,fontsize=12)
t=np.linspace(0,8,241)
b.plot(t,[100*absorption(8,u) for u in t],color=green,lw=2)
r=[r for r in read("when-sequential") if r["n"]=="8" and r["schedule"]=="regular"]
pts=[int(r1["time"]) for r1 in r]
b.scatter(pts,[100*float(r1["coherent"]) for r1 in r],color=green,s=34,zorder=3)
b.plot([0]+pts,[0]+[100*float(r1["reset"]) for r1 in r],color=orange,marker="o",lw=1.8)
b.text(.5,38,"Keep the remaining wave",color=green,weight="bold")
b.text(.5,33.8,"41.50% after eight checks",fontsize=10,color=green)
b.text(4.65,7.3,"Start over each time",color=orange,weight="bold")
b.text(4.65,3.7,"1.27% after eight checks",color=orange,fontsize=10)
b.set_ylim(-1,45)
b.set_xlim(-.08,8.16)
b.set_xticks(range(9))
b.set_ylabel("Perfect labels so far (%)")
b.set_xlabel("Wait in units of the inverse rate",labelpad=7)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.17)
    ax.tick_params(length=0,pad=5)
    ax.spines["left"].set_visible(False)
fig.text(.034,.039,"The green curve is an upper bound. Dots are attainable together. The same unread wave also permits no time label at all.",fontsize=10,color=gray)
fig.savefig(ROOT/"when.png",dpi=180)
