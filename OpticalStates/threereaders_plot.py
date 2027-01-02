import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,green,orange
style(plt)
rows=read("threereaders-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.4),layout="constrained")
for i in range(4):
    for j in range(4-i):
        k=3-i-j
        x=j+k/2
        y=k*np.sqrt(3)/2
        c=orange if i==j==k else green
        a.scatter([x],[y],color=c,s=70)
        a.text(x,y+.14,f"{i}, {j}, {k}",ha="center",fontsize=9)
a.set_aspect("equal")
a.set(xlim=(-.5,3.5),ylim=(-.48,3.1),title="Three photons have ten equal allocations")
a.text(1.5,-.39,"Only the center leaves every reader silent",ha="center",c=orange,fontsize=10)
a.axis("off")
p=[r for r in rows if r["case"]=="optimum" and int(r["n"])>0]
x=np.array([int(r["n"]) for r in p])
y=np.array([float(r["score"]) for r in p])
b.bar(x,y,color=[green if j==1 else orange if j==3 else blue for j in x],width=.68)
b.axhline(.1,c=orange,ls="--",lw=1)
b.scatter([1],[0],s=35,c=green,zorder=3)
b.set(xticks=x,ylim=(-.014,.28),yticks=[0,.05,.10,.15,.20,.25],
      title="Only one photon can reach zero",xlabel="Input photon number",ylabel="Smallest mean squared count error")
fig.savefig(ROOT/"threereaders.png",dpi=180)
