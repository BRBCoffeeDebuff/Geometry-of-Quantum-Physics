import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,gray,green
style(plt)
D=read("commonheight-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.25),layout="constrained")
for d,c in [(2,blue),(3,green),(5,orange)]:
    v=[r for r in D if r["case"]=="frontier" and float(r["d"])==d]
    a.plot([float(r["ratio"]) for r in v],[float(r["large"]) for r in v],label=str(d)+" full modes",lw=2.5,color=c)
a.scatter([1],[1],s=30,color=gray,zorder=4)
a.set(xlabel="Twice the measured spread / average per mode",ylabel="Largest allowed full reading / average",xlim=(0,1.03),ylim=(.9,5.1),title="A large fluctuation forces equality")
a.legend(frameon=False,fontsize=9)
for y,values,c,name in [(1,[0,1],blue,"Dim mode + blank"),(0,[.3,1.3],orange,"Bright mode + blank")]:
    b.plot(values,[y,y],lw=4,color=c,alpha=.4)
    b.scatter(values,[y,y],s=130,color=c,zorder=3)
    for x in values:
        b.text(x,y+.145,f"{x:g}",ha="center",fontsize=10)
    b.text(.8,y-.31,name,ha="center",fontsize=10)
b.axvline(1.6,ls="--",color=orange,lw=1)
b.axvline(1,ls="--",color=blue,lw=1,alpha=.5)
b.set(xlabel="Possible individual amounts after 50/50 mixing",yticks=[],xlim=(-.1,1.75),ylim=(-.6,1.62),title="Same spread, different full amounts")
b.text(.8,1.43,"Each dot has probability ½",ha="center",fontsize=10,color=gray)
b.spines["left"].set_visible(False)
fig.savefig(ROOT/"commonheight.png",dpi=180)
