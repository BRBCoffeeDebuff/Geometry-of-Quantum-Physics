"""Changing the observed count with the incident state held fixed."""
from common import ROOT,read,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,4.7))
fig.subplots_adjust(left=.063,right=.971,top=.736,bottom=.18,wspace=.27)
fig.text(.063,.90,"Losing a quantum can make a single count more likely",weight="bold",size=17)
fig.text(.063,.813,"A fixed two-step electron on the left  •  a search over filters at each input energy on the right",color=gray)
r=read("filter-data")
x=[float(v["eta"]) for v in r]
for field,label,c in (("p0","Zero",gray),("p1","One",blue),("p2","Two",orange)):
    a.plot(x,[float(v[field]) for v in r],label=label,c=c,lw=2.4)
a.set(xlabel="Fraction of fundamental power collected",ylabel="Probability",xlim=(0,1),ylim=(0,.92))
a.legend(loc="center",frameon=False,ncol=3,fontsize=10,handlelength=1.6,columnspacing=1.1)
a.text(.5,.79,"75% singles",ha="center",color=blue,weight="bold")
r=[v for v in read("filter-opt") if 3<=int(v["n"])<=16]
for field,c,label in (("sharp",gray,"Sharp threshold"),("upper_band",blue,"Partial edge allowed")):
    b.plot([int(v["n"]) for v in r],[float(v[field]) for v in r],"o-",label=label,c=c,lw=1.6,ms=4)
b.axhline(.82849950686,ls=":",lw=1.5,c=green)
b.text(9,.845,"Long-ring limit  82.85%",color=green)
b.legend(frameon=False,loc="lower right",fontsize=10)
b.set(xlabel="Input energy in steps",ylabel="Best single probability",ylim=(.772,.853),xticks=range(3,17,2))
fig.savefig(ROOT/"filter.png",dpi=180)
