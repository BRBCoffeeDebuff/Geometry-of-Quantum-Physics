"""47R. Joint choice and the fixed-seed exception."""
import matplotlib.pyplot as plt
from common import read,style,blue,green,orange,ROOT,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
rows=[r for r in read("oneline-data") if r["case"]=="0" and r["N"]=="32768"]
rows.sort(key=lambda r:float(r["energy"]))
names={"center":"One line","moved":"Off center","comb":"Nine lines",
       "reversed":"Three lines","island":"Extra island","fine":"Fine stripes"}
a.barh([names[r["rule"]] for r in rows],[float(r["energy"]) for r in rows],
       color=[green]+[blue]*5,height=.63)
a.set_xscale("log")
a.set(xlim=(2,100),xlabel="Minimum energy plus weighted error (log scale)")
a.set_xticks([3,5,10,20,50,100],labels=["3","5","10","20","50","100"])
a.invert_yaxis()
a.set_title("When we can choose the wave",fontsize=13,weight="bold")
rows=read("oneline-pair")
for k,c in [("minus",orange),("plus",blue)]:
    b.plot([float(r["reading"]) for r in rows],[float(r[k]) for r in rows],
           lw=2.4,color=c,label=k.capitalize())
for x in [-2.,0.,2.]:
    b.axvline(x,color=gray,ls=":",lw=1)
b.set(xlim=(-5,5),ylim=(0,.82),xlabel="Position reading",ylabel="Density given the sign")
b.set_title("When we must use two starting peaks",fontsize=13,weight="bold")
b.legend(frameon=False,ncol=2,loc="upper center")
fig.savefig(ROOT/"oneline.png",dpi=180)
