"""Three ways of distributing phase from one copy, and an excluded control."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,orange,blue,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.6),layout="constrained")
D={x["method"]:x for x in read("phaseprice-summary")}
colors=[gray,blue,green,orange]
x=np.linspace(.24,.75,180)
a.fill_between(x,.45,np.minimum(2/3,.5+x/4),where=(x<=.5),color=blue,alpha=.09)
a.axvspan(.5,.75,color=orange,alpha=.07)
a.plot(x,.5+x/4,color=blue,lw=2)
a.axhline(2/3,color=green,ls="--")
a.axvline(.5,color=orange,ls="--")
a.text(.485,.69,"Pair limit",color=orange,ha="right")
a.text(.25,.673,"Unrestricted limit",color=green,fontsize=10)
a.set(xlim=(.24,.75),ylim=(.45,.72),xlabel="Mean correlation on two perpendicular axes",ylabel="Single-receiver phase contrast")
for k,col in zip(["estimate","pair","central"],colors):
    a.scatter(float(D[k]["C"]),float(D[k]["R"]),color=col,s=65,zorder=4)
a.annotate("Optimum with\nsimple pairs",xy=(.5,.625),xytext=(.535,.56),
           arrowprops=dict(arrowstyle="->",color=blue),color=blue,fontsize=10)
a.set_title("A cost for keeping the pairs simple",weight="bold",fontsize=12,pad=10)
p=np.arange(4)
v=[float(D[k]["R"]) for k in ["estimate","pair","central","label"]]
b.barh(p,v,color=colors,height=.53)
b.set(xlim=(0,1.17),yticks=p,yticklabels=["Measure, then prepare","Pairs fit the arrow rule","Unrestricted quantum","Given the label*"],xlabel="Single-receiver phase contrast")
b.set_ylim(3.95,-.5)
for i,f in enumerate(v):b.text(f+.023,i,f"{100*f:.1f}%",va="center",fontsize=11)
b.set_title("Who knows the input phase?",weight="bold",fontsize=12,pad=10)
b.text(.015,3.65,"* Uses extra information about the source",color=orange,fontsize=10)
fig.savefig(ROOT/"phaseprice.png",dpi=180)
