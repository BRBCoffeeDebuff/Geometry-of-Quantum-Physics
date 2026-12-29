"""40C. Retuning changes the cost of using linear meters."""
from common import read,style,ROOT,blue,orange,green,gray
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,5.55))
fig.subplots_adjust(top=.732,bottom=.231,left=.076,right=.965,wspace=.29)
fig.text(.033,.914,"A fairer test of a less efficient meter",fontsize=19,weight="bold")
fig.text(.033,.836,"Let each readout choose its own wave shapes under the same limit on blank signals. Count every photon launch, including misses.",color=gray)
data=[r for r in read("adjust-data") if float(r["d"])==1.e-4 and float(r["a"])==.5]
rows=[next(r for r in data if r["kind"]==k) for k in ("exact","annulus")]
x=np.arange(2)
for col,offset,key,name in [(gray,-.17,"fixed","Initial weights"),(green,.17,"joint","Retuned")]:
    y=[100*float(r[key]) for r in rows]
    a.bar(x+offset,y,.32,color=col,label=name)
    for i,j in enumerate(y):
        a.text(i+offset,j-.78 if j>10 else j+.33,f"{j:.2f}",color="white" if j>10 else col,ha="center",weight="bold")
a.set(xlim=(-.55,1.55),xticks=x,xticklabels=["Exact scaled rule","Narrow ring"],
      ylabel="Signals leaving vacuum per 100 photons",ylim=(0,13))
a.axhline(11.37,lw=1,ls=":",color=gray)
a.text(.45,11.77,"Proved ceiling   11.37",ha="center",color=gray)
a.legend(loc="upper left",frameon=False,fontsize=9.5,bbox_to_anchor=(.0,.865))
a.set_title("One blank signal per 10,000 allowed",pad=11,weight="bold",fontsize=12)
rows=read("adjust-curve")
for k,col,label in [("upper",gray,"Probe bound"),("annulus",green,"Narrow ring"),("exact",blue,"Exact scaled rule")]:
    y=[100*float(r[k]) for r in rows]
    b.plot(np.arange(2,33),y,ls="--" if k=="upper" else "-",color=col,label=label,lw=2)
b.set(xlim=(2,32),ylim=(0,101),xticks=[2,4,8,16,24,32],xlabel="Blank allowance   10⁻ⁿ    (axis shows n)",
    ylabel="Share of full interval bound  (%)")
b.set_title("The relative loss eventually fades",weight="bold",fontsize=12,pad=11)
b.legend(frameon=False,loc="lower right",fontsize=9.5)
fig.text(.033,.052,"Both panels use the smooth design with exponent 1/2. On the right all the absolute success rates fall toward zero.",color=gray,fontsize=9.8)
fig.savefig(ROOT/"adjust.png",dpi=180)
