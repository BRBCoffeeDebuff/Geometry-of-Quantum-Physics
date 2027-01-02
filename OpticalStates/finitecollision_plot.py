import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from common import read,ROOT,style,blue,orange,gray,green,ink
style(plt)
D=read("finitecollision-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),layout="constrained")
a.set(xlim=(-1.5,4),ylim=(-.72,4.65),title="The five mixers share output directions")
a.axis("off")
names=["D+","C+","E","C−","D−"]
slots=[["w","s+","y","·"],["w","s+","t+","r+"],["w","t−","t+","·"],
       ["w","t−","s−","r−"],["w","y","s−","·"]]
for j,row in enumerate(slots):
    a.text(-.85,4-j,names[j],va="center",ha="right",fontweight="bold")
    for i,k in enumerate(row):
        color=blue if k=="w" else green if k.startswith("t") else orange if k.startswith("s") else gray
        a.add_patch(FancyBboxPatch((i-.41,4-j-.345),.82,.69,boxstyle="round,pad=.01,rounding_size=.06",fc=color,ec="none",alpha=.95 if k!="·" else .18))
        a.text(i,4-j,k,va="center",ha="center",color="white" if k!="·" else ink,fontsize=13)
a.text(1.28,-.62,"Same symbol means same ray. Dots denote separate fillers.",ha="center",fontsize=9)
values=[100*float(r["minimum"]) for r in D if r["test"]=="five"]
b.bar(range(6),values,color=blue,width=.54)
b.scatter(range(1,6),[0]*5,color=orange,s=42,zorder=3)
b.text(0,values[0]+.06,"1.472%",ha="center",fontsize=10)
b.set(xticks=range(6),xticklabels=["All five","−C+","−D+","−C−","−D−","−E"],ylim=(-.06,1.78),
      xlabel="Full test or one omitted mixer",ylabel="Least possible worst collision rate (%)",
      title="Removing a mixer opens a loophole")
fig.savefig(ROOT/"finitecollision.png",dpi=180)
