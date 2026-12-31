"""41X. A fourth rate separates two sources too weakly for the stated calibration."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,orange,green,blue,ink
style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.8))
fig.subplots_adjust(left=.08,right=.97,bottom=.17,top=.75,wspace=.29)
fig.text(.025,.91,"How much does a fourth decay rate add?",color=ink,fontsize=17,weight="bold")
rows=read("widths-data")
for j,(b,col) in enumerate(zip([.2,.4,.6,.8],[blue,green,orange,ink])):
    r=[z for z in rows if float(z["b"])==b]
    x=np.array([float(z["pitch"]) for z in r])
    p,q=(np.array([float(z[k]) for z in r]) for k in ["A","B"])
    if j<3:
        ax.plot(x,p*100,color=col,lw=2.8,label=f"b = {b}")
        ax.plot(x,q*100,color="white",lw=1.05,linestyle=(0,(4,4)))
    else:
        ay.fill_between(x,-2,2,color=blue,alpha=.11)
        ay.plot(x,(p-q)*1000,color=orange,lw=2.5)
        ay.axhline(0,color=ink,lw=.9)
        ay.plot(1.5,1000*(p-q)[100],marker="o",color=ink)
        ay.annotate("Fixed test",xy=(1.5,1000*(p-q)[100]),xytext=(1.27,.94),
                 arrowprops={"arrowstyle":"->","color":ink})
        ay.text(2,-1.6,"Combined calibration range",ha="center",color=blue)
ax.legend(frameon=False,loc="upper center",ncol=3,fontsize=9.5)
ax.set_ylim(0,ax.get_ylim()[1]*1.22)
ax.set_title("Two sources match across every pitch",pad=14)
ay.set_title("At b = 0.8 the gap is too small",pad=14)
for a in [ax,ay]:
    a.set_xlabel("Resonator pitch")
    a.set_xlim(.5,3.5)
ax.set_ylabel("Stored fraction (%)")
ay.set_ylabel("Difference per 1,000 launches")
fig.savefig(ROOT/"widths.png",dpi=180)
