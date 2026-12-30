"""Where the angular interpolation needs more resolution."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,orange,green,blue,gray
from neardark import knots
import numpy as np
style(plt)
fig,(left,right)=plt.subplots(1,2,figsize=(10.5,4.15),layout="constrained")
colors=[gray,blue,green]
rows=read("neardark-data")
for j,row in enumerate(rows):
    a=np.degrees(2*np.arctan(np.array(knots(j),float)))
    left.vlines(a,j-.14,j+.14,lw=1.9,color=colors[j])
    right.scatter(j,float(row["gap"])*1e6,s=68,color=colors[j],zorder=3)
    right.annotate(f'{1e6*float(row["gap"]):,.3g}',(j,float(row["gap"])*1e6),xytext=(8,11) if j==2 else (8,4),
                   textcoords="offset points",color=colors[j])
left.axvline(30,ls=":",color=gray,lw=1)
left.set(xlim=(25,35),yticks=[0,1,2],yticklabels=["12 axes","18 axes","24 axes"],
         xlabel="Local direction (degrees)",ylim=(-.45,2.5))
left.set_title("Magnifying one of three clusters",fontsize=12,weight="bold")
right.semilogy(range(3),[1e6*float(x["gap"]) for x in rows],lw=1,color=gray)
right.axhline(2,color=orange,ls="--",lw=1.6)
right.text(.08,2.8,"Exact certificate at 2 ppm",color=orange,fontsize=10)
right.set(xticks=[0,1,2],xticklabels=["12","18","24"],xlim=(-.18,2.52),ylim=(.7,6500),
          xlabel="Number of axes",ylabel="Uniform replacement (parts per million)")
right.set_title("Numerical fit and exact guarantee",fontsize=12,weight="bold")
fig.savefig(ROOT/"neardark.png",dpi=180)
