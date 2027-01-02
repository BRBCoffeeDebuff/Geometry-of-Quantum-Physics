import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from math import comb
from common import read,ROOT,style,blue,green,orange,gray

style(plt)
fig,(ax,b)=plt.subplots(1,2,figsize=(9.6,4.1),layout="constrained")
m=8
D=[r for r in read("overlapcost-data") if r["m"]=="8"]
x=np.unique(np.r_[np.linspace(.17,.52,421),1/3,2/7,3/7])
k=np.arange(1,m+1)
ys=[]
for s in range(2,m+1):
    knots=[(m/j*(1-comb(m-s,j)/comb(m,j))-1)/s for j in k]
    y=np.interp(1+x*(m-1),k,knots)
    ys.append(y)
    ax.plot(x,y,c=gray,alpha=.4,lw=1)
ax.plot(x,np.max(ys,axis=0),color=blue,lw=2.1,label="Worst input")
sel=[r for r in D if .17<float(r["C"])<.52]
ax.scatter([float(r["C"]) for r in sel],[float(r["finite_lp"]) for r in sel],s=29,
           c=orange,zorder=3,label="Numerical search")
ax.set_xlabel("Remaining interference")
ax.set_ylabel("Expected squared movement")
ax.set_title("Costs for two to eight lit paths")
ax.legend(loc="lower left",frameon=False,fontsize=9)
b.bar(np.arange(2,9),[np.interp(1/3,x,y) for y in ys],color=[blue,orange]+[blue]*5,width=.7)
b.axhline(1/3,ls="--",color=green,lw=1.6,label="Earlier lower bound")
b.set_xlabel("Number of paths illuminated")
b.set_xticks(np.arange(2,9))
b.set_ylim(0,.416)
b.set_title("At one third interference")
b.legend(loc="upper right",frameon=False,fontsize=8.5)
b.text(3,.37,"0.3598",ha="center",fontsize=10)
for a in (ax,b):
    a.grid(axis="y",alpha=.16)
fig.suptitle("Which of eight paths should we light to test the meter?",fontsize=14)
fig.savefig(ROOT/"overlapcost.png",dpi=155)
