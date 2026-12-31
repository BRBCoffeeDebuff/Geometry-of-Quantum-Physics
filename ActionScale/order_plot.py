"""Resolution of a two-clock test and the price of watching two strings."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.9))
fig.subplots_adjust(left=.08,right=.97,top=.71,bottom=.18,wspace=.31)
fig.text(.06,.91,"A stronger order test can require a very rare observation",weight="bold",size=17)
fig.text(.06,.822,"The clock ratio is 1.50. Only strict reversals count. An exact tie is silent.",color=gray)
r=[t for t in read("order-data") if t["r"]=="3/2" and int(t["N"])>=3]
col=lambda d,k:np.asarray([float(x[k]) for x in d])
a.fill_between(col(r,"N"),col(r,"lo"),col(r,"hi"),step="post",color=blue,alpha=.14)
for k in ("lo","hi"):
    a.step(col(r,"N"),col(r,k),where="post",color=blue)
a.axhline(1.5,color=green,lw=1.3,ls="--")
a.scatter([8],[1.8],color=orange,zorder=5)
a.annotate("1.80 fails at 8",xy=(8,1.8),xytext=(18,1.88),color=orange,arrowprops=dict(arrowstyle="->",color=orange))
a.set(xlabel="Maximum number of clocks",ylabel="Mechanical gap ratio",xlim=(3,64),ylim=(.96,2.04))
a.set_title("Ratios still allowed by the ordering",size=12,pad=11)
d=[t for t in read("order-cost") if t["r"]=="3/2" and 0<float(t["shift"])<=.31][:4]
pos=np.arange(4)
heights=col(d,"log10_trials_for_one")
b.bar(pos,heights,color=orange,width=.57)
for i,row in enumerate(d):
    b.text(i,heights[i]+1.2,row["N"]+" clocks",ha="center",size=10)
b.set_xticks(pos,[f'{float(u["s"]):.2f}' for u in d])
b.set(xlabel="Actual gap ratio in the comparison",ylabel="Mean trials for either string",ylim=(0,50))
b.set_yticks([0,10,20,30,40],[r"$1$",r"$10^{10}$",r"$10^{20}$",r"$10^{30}$",r"$10^{40}$"])
b.set_title("Cost at the first strict reversal",size=12,pad=11)
fig.savefig(ROOT/"order.png",dpi=180)
