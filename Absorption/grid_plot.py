"""Two competing finite-angle errors and failure of setting isolation."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,ink,gray,blue,green,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,4.9))
fig.subplots_adjust(top=.72,bottom=.18,left=.09,right=.97,wspace=.31)
d=sorted(read("grid-stress"),key=lambda r:int(r["grid"]))
s=sorted(read("grid-sample"),key=lambda r:int(r["grid"]))
x=[int(r["grid"]) for r in d]
for tag,c,name in [("low",blue,"Lower test"),("high",green,"Upper test")]:
    a.plot(x,[float(r["bound_"+tag]) for r in d],lw=2.5,c=c,label=name)
    a.scatter(x,[float(r["max_"+tag]) for r in d],s=25,color=c,ec="white",zorder=4)
a.set_yscale("log")
a.set_ylabel("Absolute error in angle averaging")
a.set_title("Worst-case allowances",loc="left",pad=12,fontsize=12)
a.legend(frameon=False)
for key,col,name in [("fixed_squeeze",blue,"Fixed direction"),("leaked_squeeze",orange,"Follows the setting")]:
    b.plot(x,[float(r[key]) for r in s],marker="o",ms=4,lw=2.4,c=col,label=name)
b.axhline(.8,ls="--",c=gray)
b.text(2,.72,"Upper test threshold",fontsize=10,c=gray)
b.set_ylabel("Mean concentration score")
b.set_title("If the source learns the chosen angle",loc="left",pad=12,fontsize=12)
b.legend(loc="center right",frameon=False)
b.set_ylim(0,1.07)
for ax in a,b:
    ax.set_xscale("log",base=2)
    ax.set_xticks([1,4,16,64,512,8192],labels=["1","4","16","64","512","8192"])
    ax.set_xlabel("Available reference angles")
    ax.grid(axis="y",alpha=.18)
fig.text(.05,.92,"A finite menu works if the source cannot follow the choice",weight="bold",size=16)
fig.text(.05,.83,"Left, bounds and stress checks on the smoothed functions. Right, a squeezed input at the upper endpoint.",c=gray)
fig.savefig(ROOT/"grid.png",dpi=180)
