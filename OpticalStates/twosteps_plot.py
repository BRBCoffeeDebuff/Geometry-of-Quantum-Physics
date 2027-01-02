import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange
style(plt)
q=read("twosteps-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.45),layout="constrained")
t=[r for r in q if r["case"]=="best"]
x=np.array([float(r["middle"]) for r in t])
a.plot(x,1/np.maximum(x,1-2*x),color=orange,lw=2,label="Least continuous cost")
a.plot(x,[float(r["price"]) for r in t],color=blue,ls="--",lw=2,label="Least two-step cost")
a.plot(x,1/(1-x),ls=":",lw=2,color=green,label="Bound from total span")
a.set(xlabel="Middle share when the smallest is zero",ylabel="Normalized cost",title="How much rotation does one report need?")
a.legend(frameon=False,fontsize=9)
t=[r for r in q if r["case"]=="mesh"]
b.axhline(3,color=orange,lw=2,label="Continuous cost")
b.plot([float(r["steps"]) for r in t],[float(r["refined"]) for r in t],color=blue,marker="o",label="Interference readings")
b.set(xlabel="Subintervals per step",xscale="log",ylabel="Normalized cost",title="Equal gaps between the three amounts")
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"twosteps.png",dpi=180)
