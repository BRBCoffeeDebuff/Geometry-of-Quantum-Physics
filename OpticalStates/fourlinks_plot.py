"""Why budgeting only the observed block gives a misleading answer."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,blue,ink,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,4.6))
fig.subplots_adjust(left=.085,bottom=.19,top=.76,right=.965,wspace=.32)
fig.text(.023,.91,"An unused part of the apparatus limits the speed",weight="bold",fontsize=18)
a.set_title("Four pairs, same three links",loc="left",pad=12,fontsize=13)
D=[x for x in read("fourlinks-data") if x["r"]=="4"]
vals=[float(t["fermion"]) for t in D]
a.bar([1,2,3],vals,color=[blue,orange,blue],width=.61)
for j,v in enumerate(vals):
    a.text(j+1,v+.03,f"{v:.3f}",ha="center",color=ink)
a.set(xlabel="Number of promotions",xticks=[1,2,3],ylabel="Spectral half-width",ylim=(0,1.34))
b.set_title("Extra cost for a small turn",loc="left",pad=12,fontsize=13)
D=[x for x in read("fourlinks-cost") if x["r"]=="4" and float(x["angle"])<=.3]
x=np.array([float(v["angle"]) for v in D])
lo=np.array([float(v["ratio"]) for v in D])
hi=float(D[0]["limit"])
b.fill_between(x,lo,hi,color=green,alpha=.13)
b.axhline(hi,color=green,lw=2.6)
b.plot(x,lo,c=blue,lw=2.6)
b.axhline(1,c=orange,ls="--",lw=1.8)
b.text(.01,hi+.009,"Achieved by exchange",color=green)
b.text(.05,1.043,"Lower bound",color=blue)
b.text(.16,1.009,"Three-pair guess",color=orange)
b.set(xlabel="Requested angle (radians)",ylabel="Cost divided by angle",ylim=(.985,1.19),xlim=(0,.3))
fig.savefig(ROOT/"fourlinks.png",dpi=180)
