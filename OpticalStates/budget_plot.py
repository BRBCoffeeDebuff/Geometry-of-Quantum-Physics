"""38E. Predict a vacuum floor and compare two routes toward its asymptotic rate."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, blue, orange, gray, green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.9),layout="constrained")
d=read("budget-curve")
x,y=[np.array([float(r[k]) for r in d]) for k in ("cap","unit_floor")]
a.semilogy(x,100*y,c=blue,lw=2.4)
a.fill_between(x,100*y,1e-7,color="#e0edf6")
v=read("budget-data")[1]
for key,color in (("unit_dark",orange),("floor",blue)):
    a.scatter(float(v["budget"]),100*float(v[key]),s=36,c=color,zorder=5)
a.text(3,10,"Best for the parabolic pulse",color=orange,fontsize=10)
a.text(4.6,.33,"Energy bound",color=blue)
a.text(2.6,1.2e-5,"Excluded at unit sensitivity",color=blue,fontsize=10)
a.set(xlabel="Window length × mean angular frequency",ylabel="Nonblank rate on vacuum (%)",
      xlim=(2,12),ylim=(1e-7,50))
a.set_title("Energy sets a minimum response",loc="left",pad=14)
d=read("budget-pairs")
for j,col,name in ((0,gray,"Fixed width"),(1,green,"Narrowing toward the center")):
    x,y=[np.array([float(r[k]) for r in d[j::2]]) for k in ("carrier","rate")]
    b.semilogx(x,y,"o-",lw=2,ms=4,color=col,label=name)
b.axhline(np.pi/2,color=blue,ls="--",lw=1.6)
b.text(1.2,1.61,"Sharp limiting rate   π/2",color=blue,fontsize=10)
b.set(ylabel="−log(vacuum response) / energy budget",
      xlabel="Carrier frequency on the stretched clock",ylim=(.25,1.74))
b.legend(frameon=False,loc="lower right",fontsize=10)
b.set_title("Where to put the oscillations",loc="left",pad=14)
fig.savefig(ROOT/"budget.png",dpi=180)
