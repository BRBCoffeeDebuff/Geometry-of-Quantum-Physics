"""44U. Minimum sum and independently measured departure."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,5.1),gridspec_kw={"width_ratios":[1.1,1]})
rows=read("twodelays-data")
for key,name,col,ls in [("single","Minimum time",blue,"-"),("five","Five delays",orange,"--"),
                        ("triple","Three passes",green,":")]:
    a.plot([float(x["deg"]) for x in rows],[float(x[key]) for x in rows],ls=ls,color=col,label=name,lw=2.25)
a.set(xlim=(0,180),ylim=(-.03,1.06),xticks=np.arange(0,181,30),xlabel="Phase per step (degrees)",ylabel="Power fraction in first output")
a.legend(frameon=False,loc="upper center",bbox_to_anchor=(.5,-.17),ncol=3,fontsize=9,columnspacing=1.1)
a.set_title("The same two perfect endpoints",fontsize=12,loc="left",weight="bold")
r={x["mode"]:x for x in read("twodelays-grid") if x["n"]=="393216"}
names=["single","five","resonant","unequal","triple"]
labels=["One pass","Five delays","Narrow dip","Unequal","Three passes"]
for j,key in enumerate(names):
    v=r[key]
    x,y=map(float,[v["plus"],v["minus"]])
    b.barh(j,x,color=blue,height=.55,label="At 0°" if not j else None)
    b.barh(j,y,left=x,color=orange,height=.55,label="At 180°" if not j else None)
    b.text(x+y+.06,j,f"{x+y:.3f}",va="center",fontsize=9)
b.axvline(1,color=gray,ls="--",lw=1.2)
b.set(yticks=range(5),yticklabels=labels,xlabel="Sum of normalized group delays",xlim=(0,3.52),ylim=(4.51,-.68))
b.set_title("What the clock sees",fontsize=12,weight="bold",loc="left")
b.legend(frameon=False,loc="upper right",fontsize=9)
a.grid(alpha=.13)
b.grid(axis="x",alpha=.13)
fig.tight_layout(pad=1.45,w_pad=2)
fig.savefig(ROOT/"twodelays.png",dpi=180)
