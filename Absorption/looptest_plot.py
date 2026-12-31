"""What the experiment samples and how a coarse comparison can miss it."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,ink,gray,orange,blue,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.9),gridspec_kw={"width_ratios":[1,1.35]})
fig.subplots_adjust(top=.72,bottom=.17,left=.075,right=.96,wspace=.34)
points = np.array([(float(r["x"]),float(r["y"])) for r in read("looptest-settings")])
for z,v in zip(points,np.roll(points,-1,axis=0)):
    a.annotate("",xy=v,xytext=z,arrowprops={"arrowstyle":"->","lw":1.8,"color":blue if v[0]!=z[0] else green})
a.scatter(points[:,0],points[:,1],s=12,c=ink)
a.text(.50,.14,"+ early",color=blue,ha="center",weight="bold")
a.text(.50,.79,"− early",color=blue,ha="center",weight="bold")
a.text(.14,.5,"− late",color=green,ha="center",va="center",rotation=90,weight="bold")
a.text(.86,.5,"+ late",color=green,ha="center",va="center",rotation=90,weight="bold")
a.set(xlim=(-.07,1.07),ylim=(-.07,1.07),xlabel="Early setting",ylabel="Late setting",aspect="equal")
a.set_title("Choose one arrow at random",loc="center",pad=12,fontsize=12)
for key,c,label in [("mean",orange,"Forward copy"),("hidden_mean_loop",blue,"One minimum, example")]:
    d=sorted((int(r["mesh"]),float(r[key])/(1 if key=="mean" else 4)) for r in read("looptest-data") if r["copy"]=="0.75")
    b.plot(*zip(*d),color=c,lw=2,marker="o",ms=4,label=label)
b.set_xscale("log",base=2)
b.set_xticks([1,2,4,8,16,32,64],labels=["1","2","4","8","16","32","64"])
b.axhline(0,c=gray,ls="--")
b.text(5,.015,"Ceiling for one minimum",c=gray,fontsize=10)
b.scatter([5],[.125],s=92,c=orange,zorder=4,ec="white")
b.set(xlabel="Steps along each side",ylabel="Mean score",ylim=(-.39,.24))
b.set_title("Copy the first mark 75% of the time",loc="left",pad=12,fontsize=12)
b.legend(frameon=False,loc="lower right")
fig.text(.05,.92,"A one-way memory fails the loop test for a single minimum",weight="bold",size=16)
fig.text(.05,.83,"Signals go from early to late. Each point on the square uses a fresh preparation.",color=gray)
fig.savefig(ROOT/"looptest.png",dpi=180)
