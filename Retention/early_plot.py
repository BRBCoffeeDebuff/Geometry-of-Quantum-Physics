"""A causal upper envelope and its reconstruction by least squares."""
from common import ROOT, read, style, green, blue, orange, gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,5.85))
fig.subplots_adjust(left=.084,right=.962,bottom=.238,top=.714,wspace=.26)
fig.text(.044,.919,"The spectrum gives a fastest possible response",weight="bold",size=16)
fig.text(.044,.837,"Three devices agree on transmission and polarization at every frequency. Only one reaches the bound at every deadline.",color=gray)
rows = read("early-data")
for d,c,label in ((0,green,"Earliest device"),(1,orange,"One-slot wait"),(4,blue,"Four-slot wait")):
    r = [float(q["cumulative"])*100 for q in rows if q["source"]=="H" and q["detector"]=="all"
         and int(q["delay"])==d and q["path"]=="0"]
    p = np.pad(r,(0,7-len(r)),mode="edge")
    a.step(np.arange(7),p,where="post",lw=2.6,color=c,label=label,ls="-" if d==0 else "--")
    a.plot(np.arange(len(r)),r,"o",ms=5,color=c,clip_on=False)
a.set(xlim=(0,5.4),ylim=(0,46),xlabel="Deadline (slots after first possible arrival)",
      ylabel="Transmitted by deadline (% of launches)")
a.set_title("A pulse in one polarization",loc="left",pad=13,weight="bold",size=12)
a.legend(frameon=False,fontsize=9.7,loc="lower right")
r = [d for d in read("early-refine") if d["model"]=="matrix" and d["samples"]=="512" and int(d["continuation"])<=8]
x = [int(d["continuation"]) for d in r]
y = [float(d["estimate"])*100 for d in r]
b.axhline(36,color=green,lw=2,ls="--",label="Exact earliest bound")
b.plot(x,y,color=blue,lw=2,marker="o",label="Computed upper bound")
b.set(xlim=(-.3,8.3),ylim=(35.35,42.45),xticks=[0,1,2,4,6,8],xlabel="Additional slots allowed in the calculation",
      ylabel="First-slot upper bound (%)")
b.set_title("Recovering the first-slot limit",loc="left",pad=13,weight="bold",size=12)
b.legend(frameon=False,fontsize=9.7,loc="upper right")
for v in (a,b):
    v.set_axisbelow(True)
    v.grid(axis="y",alpha=.18)
fig.text(.044,.081,"A separate loss port takes 58.24% in each case. A wait affects only one internal combination of paths.",color=gray,size=10)
fig.text(.044,.035,"The calculation on the right uses the spectrum alone. Extra slots are mathematical variables. The input flash does not change.",color=gray,size=10)
fig.savefig(ROOT/"early.png",dpi=180)
