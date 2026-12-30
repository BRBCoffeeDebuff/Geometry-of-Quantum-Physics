import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
import numpy as np
style(plt)
q=read("oneorder-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.5),layout="constrained")
x=np.linspace(0,1.6,300)
alpha=2*np.pi/3
c=(2+1.5/(alpha*np.sin(alpha)))/3
y=2/3*(c*(1-np.cos(alpha*x))+(1-c)*(1-np.cos(2*alpha*x)))
a.plot(x,x,color=gray,ls="--",label="Price of one rate")
a.plot(x,y,color=green,lw=2.2,label="Two measured harmonics")
a.scatter([0,1],[0,1],color=blue,s=40,zorder=3)
a.set(title="Only zero and one touch the price",xlabel="Absolute difference of phase rates",ylabel="Price or certified lower bound")
a.legend(frameon=False,fontsize=9)
t=[d for d in q if d["case"]=="coupled"]
for lab,c,name in [("price",blue,"Price on initial state"),("zero",orange,"Chance of no mark")]:
    b.plot([float(v["parameter"]) for v in t],[float(v[lab]) for v in t],color=c,marker="o",lw=2,label=name)
b.set(title="Coupled controls still pass every word",xscale="log",xlabel="Strength of common added generator",ylabel="Cost or probability",ylim=(-.04,1.05))
b.legend(frameon=False,fontsize=9,loc="center right")
fig.savefig(ROOT/"oneorder.png",dpi=180)
