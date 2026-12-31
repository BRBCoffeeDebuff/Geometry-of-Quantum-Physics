import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,blue,orange,green,gray,style

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.4,4.15),layout="constrained")
r=read("disjoint-data")
ax=axes[0]
for kind,color,label in (("other",blue,"Other representations"),("mark",green,"Single wave or reverse")):
    t=[a for a in r if a["kind"]==kind and a["m"]=="4"]
    ax.scatter([int(a["degree"]) for a in t],[float(a["quarter"]) for a in t],s=20,color=color,alpha=.8,label=label)
ax.axhline(.1,c=orange,ls="--",label="Proved lower limit for others")
ax.set(xlabel="Boxes in the four-path diagram",ylabel="Double-dark probability",title="Two disjoint quarter turns",ylim=(-.022,.45))
ax.legend(frameon=False,fontsize=9,loc="upper left")
r=read("disjoint-minima")
ax=axes[1]
x=[int(a["m"]) for a in r]
t=[4+.01*i for i in range(401)]
ax.plot(t,[2/(m*(m+1)) for m in t],lw=2,color=orange,label="Analytic limit")
ax.scatter(x,[float(a["least"]) for a in r],s=42,color=blue,zorder=4,label="Smallest in the survey")
ax.set(xlabel="Number of paths",ylabel="Least double-dark probability",title="How the separation shrinks",xticks=x,ylim=(0,.12))
ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"disjoint.png",dpi=180)
