"""42P. Endpoint cancellations of an invariant pair process."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.9))
fig.subplots_adjust(left=.06,right=.975,bottom=.18,top=.75,wspace=.33)
fig.text(.04,.91,"A pair of times can pass a test that independent patches fail",
         fontsize=16,color=ink,weight="bold")
ax.axhline(0,color=gray,lw=1)
ax.fill_between([1,2,3],[0,.65,0],0,color="#e1ebf4")
ax.plot([1,2,3],[0,.65,0],lw=1.4,c=blue)
theta=np.linspace(np.pi,0,160)
for x,z,c,sgn in [(.45,2.05,orange,1),(1.35,2.65,green,-1),(1.65,3.8,blue,1)]:
    r=(z-x)/2
    ax.plot((x+z)/2+r*np.cos(theta),r*np.sin(theta),lw=2,c=c)
    ax.scatter([x,z],[0,0],c=c,s=30)
    for u,s in [(x,sgn),(z,-sgn)]:
        ax.text(u,-.12,"+" if s>0 else "−",ha="center",va="center",color=c,fontsize=15)
ax.set_xlim(.12,4.14)
ax.set_ylim(-.25,1.64)
ax.set_aspect("equal")
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(False)
ax.set_title("Opposite contributions at the two ends",fontsize=11.5,pad=14)
ax.set_xlabel("Time along the boundary")
rows=[r for r in read("chords-data") if r["n"]=="64"]
for k,c,label in [("1.7",orange,"Larger jumps"),("1",blue,"Unit jumps"),
                   ("0.0625",green,"Small jumps")]:
    rr=[r for r in rows if r["a"]==k]
    x=[float(r["b"]) for r in rr]
    ay.semilogy(x,[float(r["expectation"]) for r in rr],marker="o",c=c,label=label)
ay.semilogy(x,[float(r["gaussian"]) for r in rr],c=ink,ls="--",label="Gaussian")
ay.legend(frameon=False,fontsize=9)
ay.set_title("All four have the same variance",fontsize=11.5,pad=14)
ay.set_xlabel("Multiplier of the tent reading")
ay.set_ylabel("Mean cosine of the scaled reading")
fig.savefig(ROOT/"chords.png",dpi=180)
