"""45G. Shutter controls and the physical product bound."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.45))
s=read("doublezero-data")
def col(q,k):
    return np.array([float(v[k]) for v in q])
a.plot(col(s,"left"),100*col(s,"both"),lw=2.3,c=blue)
a.scatter([.1,1/18],[2,100/18],c=[orange,green],s=40,zorder=4)
a.text(.096,1.56,"Equal outputs",ha="right",color=orange)
a.text(1/18,5.92,"Best pair signal",ha="center",color=green)
a.set(xlabel="Target power at left",ylabel="Two-photon coincidence (%)",ylim=(0,6.6),xlim=(0,.115))
a.set_title("A cancellation path uses input power",weight="bold",fontsize=12,loc="left")
s=[r for r in read("doublezero-masks") if r["eta"]=="1" and r["offset"]=="0" and r["two"]=="1"]
idx=[4,2,1,6,5,3,7]
z=np.arange(7)
for i,(k,c) in enumerate((("left",blue),("right",orange))):
    b.bar(z+(i-.5)*.32,col(s,k)[idx],width=.31,color=c,label=k.title()+" power")
b.scatter(z,col(s,"both")[idx],s=30,color=green,label="Coincidence",zorder=3)
b.set(xticks=z,xticklabels=["X","A","B","XA","XB","AB","XAB"],xlabel="Open path groups",ylabel="Fraction of input or trials",ylim=(-.035,.695))
b.legend(frameon=False,loc="upper center",ncol=3,fontsize=8.4,columnspacing=1.15)
b.set_title("Every pair leaves one output dark",weight="bold",fontsize=12,loc="left")
for ax in (a,b):ax.grid(axis="y",alpha=.13)
fig.tight_layout(pad=1.2,w_pad=1.7)
fig.savefig(ROOT/"doublezero.png",dpi=180)
