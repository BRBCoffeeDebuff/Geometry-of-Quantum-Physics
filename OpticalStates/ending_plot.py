"""39L. Plot the independently optimized waveform and its limiting action."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.3,5.6))
fig.subplots_adjust(top=.72,bottom=.24,left=.071,right=.975,wspace=.27)
fig.text(.03,.911,"How soon must the wave return?",fontsize=19,weight="bold")
fig.text(.032,.837,"The first part of the waveform is fixed. Its signed area must be cancelled before the source switches off.",color=gray)
rows=read("ending-pulse")
edges=[-1]+[float(r["end"]) for r in rows]
for label,col in [("optimal",blue),("uniform",orange)]:
    ax.stairs([float(r[label]) for r in rows],edges,color=col,lw=2 if label=="optimal" else 1.6,
              ls="-" if label=="optimal" else "--",baseline=None)
ax.axvspan(-1,0,color=gray,alpha=.07)
ax.text(-.937,-2.45,"Fixed start",color=gray,weight="bold",fontsize=10)
ax.text(.17,-2.7,"Flat return",color=orange,weight="bold",fontsize=10)
ax.text(.17,-6.65,"64-step return",color=blue,weight="bold",fontsize=10)
ax.annotate("",xy=(.01,-8),xytext=(.16,-6.7),arrowprops=dict(arrowstyle="->",color=blue))
ax.set(xlim=(-1.05,1.06),ylim=(-11.9,2),xticks=[-1,-.5,0,.5,1],xlabel="Time in pulse widths",ylabel="Signed field in input units")
ax.set_title("Two ways to cancel the same area",weight="bold",fontsize=12,pad=12)
grid=[z for z in read("ending-grid") if z["case"]=="box" and z["D"]=="1"]
a,b,e=([float(r[key]) for r in grid] for key in ("cells","action","energy"))
bx.plot(e,b,color=blue,lw=2,marker="o",ms=5)
bx.axhline(float(read("ending-data")[1]["infimum"]),color=green,lw=1.6,ls="--")
bx.scatter([2],[float(grid[0]["uniform"])],s=60,zorder=3,color=orange)
bx.text(2.2,.877,"Flat return",color=orange,weight="bold",fontsize=10)
bx.text(3.75,.77,"64 steps",color=blue,weight="bold",fontsize=10)
bx.annotate("",xy=(e[3],b[3]+.0015),xytext=(4,.768),arrowprops=dict(arrowstyle="->",color=blue))
bx.text(2.05,.734,"Lower limit   0.74833",color=green,weight="bold",fontsize=10)
bx.set(xlim=(1.8,5.8),ylim=(.724,.901),xlabel="Total energy in input units",ylabel="Total action in normalized units")
bx.set_title("Less action can cost more energy",weight="bold",fontsize=12,pad=12)
fig.text(.035,.062,"The blue dots use 8 to 1,024 adjustable steps. The best possible action for this deadline would require infinite energy at the two ends.",color=gray,fontsize=10.1)
fig.savefig(ROOT/"ending.png",dpi=180)
