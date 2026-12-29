"""The two one-sided bounds enclose only one possible point at the calibrated mean."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,ink,green,blue,orange,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.2,4.8))
fig.subplots_adjust(left=.078,bottom=.21,right=.97,top=.81,wspace=.29)
fig.suptitle("Two wave comparisons constrain the size of an energy transfer",fontsize=15,
             fontweight="bold",y=.97)
q=np.linspace(.75,3.7,500)
ax.fill_between(q,4/q,5.6,color=blue,alpha=.085)
ax.fill_between([.75,2],[.55,.55],[2,2],color=green,alpha=.20)
ax.plot(q,4/q,color=blue,lw=1.8)
ax.axhline(2,c=gray,ls=":",lw=1)
ax.axvline(2,c=gray,ls=":",lw=1)
data={d["source"]:d for d in read("curvature-data")}
names=["three small","two","one large"]
colors=[orange,green,blue]
for name,color,word,dx,dy in zip(names,colors,["Three small","Two units","One large"],
                                 [-28,9,9],[9,12,6]):
    a,b=float(data[name]["weak"]),float(data[name]["variance"])
    ax.scatter(a,b,c=color,s=52,zorder=5)
    ax.annotate(word,(a,b),xytext=(dx,dy),textcoords="offset points",color=color,fontsize=10)
ax.text(2.18,3.98,"Allowed by energy\nand grouping",color=blue,fontsize=10)
ax.text(.87,.93,"Passes both\nwave bounds",color=green,fontsize=10)
ax.set(xlim=(.75,3.66),ylim=(.55,5.05),title="Same mean energy of two units",
       xlabel="Response to a tiny tap",ylabel="Mean squared imbalance")
x=np.arange(2)
for i,(name,col) in enumerate(zip(names,colors)):
    d=data[name]
    vals=100*np.array([float(d["trigger"]),float(d["minus"])])
    bx.bar(x+(i-1)*.22,vals,width=.205,color=col,label=["Three small","Two units","One large"][i])
for j,row in enumerate(read("curvature-test")):
    y=100*float(row["limit"])
    bx.plot([j-.368,j+.368],[y,y],color=ink,ls="--",lw=1.6)
bx.set_xticks(x,["Tap response","Minus output"])
bx.set(title="One fixed pair of experiments",ylabel="Probability (%)",ylim=(0,60))
bx.legend(fontsize=10,frameon=False,loc="upper left")
fig.text(.5,.035,"Left   The two regions touch at one point.       Right   Dashed lines are upper limits under the model.",
         color=gray,fontsize=10,ha="center")
fig.savefig(ROOT/"curvature.png",dpi=180)
