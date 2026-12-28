"""29H. A coherent counterexample and a preparation fix."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson
from common import ROOT,read,style,ink,blue,green,gray,orange
from pulse import H,L

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.95),gridspec_kw={"width_ratios":[1,1.18]})
fig.subplots_adjust(left=.074,right=.975,top=.735,bottom=.16,wspace=.31)
fig.text(.036,.915,"Two perfect histograms can hide a faulty meter",size=19,weight="bold",color=ink)
fig.text(.036,.837,"Left, one phase at each brightness. Right, each example passes both histograms but fails on a random-phase test input.",color=gray)
v=np.array([np.sqrt(H*L),-np.sqrt(H)-np.sqrt(L),np.sqrt(2.)])
v/=np.linalg.norm(v)
U=np.eye(9)
U[:3,:3]-=2*np.outer(v,v)
x=np.arange(9)
for mu,dx,col in [(H,.19,green),(L,-.19,blue)]:
    p=poisson.pmf(x,mu)
    a.bar(x+dx,p*100,width=.36,color=col,label=f"Mean {mu:g}")
    q=(U@np.sqrt(p))**2
    a.scatter(x+dx,q*100,color=ink,s=22,zorder=3)
a.scatter([],[],color=ink,s=22,label="Faulty meter")
a.set(xlabel="Reported label",ylabel="Calibration histogram  (%)",xlim=(-.55,7.5),ylim=(0,38),xticks=np.arange(8))
a.legend(frameon=False,loc="upper right",fontsize=10)
p=np.array([100*float(row["target_dephased_wrong"]) for row in read("pulse-coherence")[:4]])
b.bar(range(4),p,width=.58,color=[orange,orange,orange,orange])
for j,t in enumerate(p):
    b.text(j,t+1.8,f"{t:.2f}%",ha="center",color=orange,weight="bold")
b.set(ylim=(0,88),xticks=range(4),ylabel="Wrong on the test input  (%)",xlabel="Number of calibration phases")
b.set_xticklabels(["1","2","3","4"])
b.text(1.95,71,"A different hidden reflection\nfor each phase grid",ha="center",fontsize=10,color=gray)
for ax in (a,b):
    ax.grid(axis="y",alpha=.12)
fig.savefig(ROOT/"pulse.png",dpi=180)
