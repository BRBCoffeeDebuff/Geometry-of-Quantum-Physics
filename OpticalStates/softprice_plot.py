"""51E. Error and resource use on two different ledgers."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray
from math import pi,sqrt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.05),layout="constrained")
z=read("softprice-data")
def col(k):
    return [float(q[k]) for q in z]
a.plot(col("B"),col("upper"),color=green,lw=2,label="Optimal, external clock")
a.plot(col("B"),col("heterodyne"),color=blue,lw=2,label="Heterodyne, external clock")
x=np.linspace(0,1,51)
a.plot(x,.5-sqrt(2)*x/pi,color=orange,lw=2,label="Optimal, clock included")
a.scatter([.6579423282],[0],color=green,zorder=3)
a.set(xlabel="Mean photons on the stated budget",ylabel="Probability of wrong sign",title="The price of the clock matters",ylim=(-.02,.53))
a.legend(frameon=False,fontsize=9)
z=read("softprice-checks")
for n,clr in [(32,orange),(96,blue),(256,green)]:
    w=[r for r in z if int(r["N"])==n]
    b.loglog([float(r["t"]) for r in w],[float(r["gap"]) for r in w],"o-",color=clr,label=f"Order {n}")
b.set(xlabel="Penalty for an error",ylabel="Width of truncation bound",title="Checking the omitted harmonics")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"softprice.png",dpi=180)
