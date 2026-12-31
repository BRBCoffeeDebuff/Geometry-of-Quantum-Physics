"""49Z. Exact compatibility curve and a parent allocation at 80 percent."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,blue,orange,gray
from onebound import blocks,FLOOR,limit
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.3,4.5),layout="constrained")
e=np.linspace(.58,1,300)
v=np.array([limit(t) for t in e])
a.plot(e,v,color=blue,lw=2.5)
a.fill_between(e,v,1,color=orange,alpha=.18)
a.fill_between(e,.88,v,color=blue,alpha=.12)
a.text(.603,.919,"One early measurement\ncan work",color=blue)
a.text(.832,.981,"It cannot work",color=orange,weight="bold")
a.scatter([FLOOR,.80,.90],[1,limit(.8),limit(.9)],s=32,c=blue,zorder=4)
a.set(xlim=(.58,1),ylim=(.88,1.008),xlabel="Registration probability per reader",ylabel="Input visibility")
a.set_title("Exact boundary for 27 records",fontsize=12,weight="bold")
m,_=blocks(.8)
b.imshow(m,cmap="Blues",vmin=0,vmax=m.max()*1.15)
tags=["Three","Pair","Single","Split","Blank"]
b.set(xticks=range(5),yticks=range(5),xticklabels=tags,yticklabels=tags,xlabel="Second choice",ylabel="First choice")
for (i,j),z in np.ndenumerate(m):
    if z>1.e-7:b.text(j,i,f"{z*100:.1f}%",ha="center",va="center",fontsize=9,
                      color="white" if z>m.max()*.66 else "#16243b")
b.set_title("How the two choices pair at 80%",fontsize=12,weight="bold")
fig.savefig(ROOT/"onebound.png",dpi=180)
