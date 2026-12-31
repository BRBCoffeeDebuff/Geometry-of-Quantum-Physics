"""Compare a one-site blind spot, the interaction region and the whole chain."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.8),gridspec_kw={"width_ratios":[1,1.08]})
fig.subplots_adjust(left=.045,right=.965,top=.71,bottom=.185,wspace=.28)
fig.text(.05,.91,"A local gap check can see what a full exchange misses in practice",weight="bold",size=17)
fig.text(.05,.82,"One site hides the error. Its direct neighbor is enough to expose it, even while the rest of the chain remains coupled.",color=gray)
a.axis("off")
a.set_xlim(-.65,5.65)
a.set_ylim(-1.7,1.6)
a.add_patch(FancyBboxPatch((-.49,-.58),1.98,1.48,boxstyle="round,pad=.08",ec=green,fc="#eff7f3",lw=1.6))
a.plot(range(6),np.zeros(6),color=gray,lw=2,zorder=1)
a.plot([0,1],[0,0],color=green,lw=3,zorder=2)
for i in range(6):
    a.scatter(i,0,s=930,color=[blue,green,gray,gray,gray,gray][i],zorder=3)
    a.text(i,0,str(i),ha="center",va="center",color="white",weight="bold")
a.text(0,.53,"Raise",ha="center",color=blue,size=11)
a.text(1,.53,"Check",ha="center",color=green,size=11)
a.text(.49,1.2,"Measure this pair",color=green,weight="bold",ha="center",size=12)
a.text(3.5,.53,"Other interacting spins",ha="center",color=gray)
a.text(2.5,-1.11,"The first spin couples directly only to spin 1.\nSpin 1 can still interact with the rest.",ha="center",va="center")
r=[u for u in read("local-data") if u["exterior"]=="uniform" and u["lam"]=="0.35" and abs(float(u["beta"])-np.log(4))<1e-8]
col=lambda k:np.array([float(u[k]) for u in r])
for k,c,label in (("one_site",blue,"Spin 0"),("global_score",orange,"Whole chain"),("two_site",green,"Spins 0 and 1")):
    b.plot(col("spins"),col(k),marker="o",color=c,lw=2.2,label=label)
b.axhline(.004,color=gray,ls="--",lw=1)
b.text(2.06,.00445,"Threshold",color=gray,fontsize=10)
b.set(xlim=(1.92,6.08),ylim=(-.001,.019),xticks=range(2,7),xlabel="Number of spins in the chain",ylabel="Expected squared distance")
b.legend(loc="upper center",ncol=3,frameon=False,bbox_to_anchor=(.5,1.16),fontsize=10)
fig.savefig(ROOT/"local.png",dpi=180)
