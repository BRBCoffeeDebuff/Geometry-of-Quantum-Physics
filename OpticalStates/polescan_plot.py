"""41W. Propagated storage and the time limit on any resonator."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,orange,blue,ink,green,ROOT
style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.8))
fig.subplots_adjust(left=.075,right=.965,bottom=.18,top=.76,wspace=.28)
fig.text(.025,.91,"What a resonator knows by the deadline",weight="bold",color=ink,fontsize=17)
rows=[q for q in read("polescan-time") if q["a"]=="2" and q["b"]=="1"
      and float(q["duration"])==160 and float(q["tolerance"])==1.e-11]
q=rows[0]
for j,(name,col) in enumerate([("plus",blue),("minus",orange)]):
    y=[float(q[p+name]) for p in ["in","out",""]]
    rect=ax.bar(np.arange(3)+(j-.5)*.32,y,.30,color=col,label="Pulse "+("+" if j==0 else "−"))
    ax.bar_label(rect,labels=[f"{100*v:.1f}%" for v in y],padding=3,fontsize=10,color=ink)
ax.set_xticks(range(3),["Arrived","Exited","Stored"])
ax.set_ylim(0,.68)
ax.set_ylabel("Fraction of full pulse norm")
ax.legend(ncol=2,frameon=False,loc="upper center")
ax.set_title("Same input fraction, different storage",pad=12)
d=read("polescan-delay")[:-2]
for field,col,label in [("past",green,"Any resonator, upper bound"),("gap",orange,"Chosen resonator, actual gap")]:
    ay.plot([float(r["delay"]) for r in d],[float(r[field]) for r in d],marker="o",lw=2,
            color=col,label=label,markersize=5)
ay.set_yscale("log")
ay.set_xscale("symlog",linthresh=.5,base=2)
ay.set_xticks([0,.5,1,2,4,8,16,32],["0","½","1","2","4","8","16","32"])
ay.set_ylim(1.e-11,1.5)
ay.set_yticks([1.,1.e-2,1.e-4,1.e-6,1.e-8,1.e-10])
ay.set_xlabel("Delay / twice the pulse width")
ay.set_title("Delaying both hides the difference",pad=12)
ay.legend(loc="lower left",frameon=False,fontsize=10)
fig.savefig(ROOT/"polescan.png",dpi=180)
