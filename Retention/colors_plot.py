"""31R. Discrete zeros and finite band averages."""
from common import ROOT, read, style, green, blue, orange, gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.85))
fig.subplots_adjust(left=.087,right=.963,top=.717,bottom=.296,wspace=.28)
fig.text(.043,.915,"Eight dark colors can hide a bright first flash",weight="bold",size=16)
fig.text(.043,.835,"A point reading samples one frequency. A band reading includes everything between its edges.",color=gray)
x = np.linspace(-.06,.94,40001)
for c,col in ((.9,blue),(.99,green)):
    t = 4*np.sin(np.pi*8*x)**2
    y = 100*c*c*t/((1-c*c)**2+c*c*t)
    a.plot(x,y,lw=1.9,color=col,label=f"{100*c*c:g}% prompt")
a.scatter(np.arange(8)/8,np.zeros(8),color=orange,zorder=4,s=32,label="Point readings")
a.set(xlim=(-.06,.94),ylim=(-6,107),xlabel="Frequency offset (cycles per slot)",ylabel="Steady transmission (%)")
a.set_title("Two rings with the same eight zeros",weight="bold",size=12,loc="left",pad=12)
a.legend(loc="upper center",bbox_to_anchor=(.5,-.26),ncols=3,columnspacing=1.1,handlelength=1.7,frameon=False,fontsize=9.4)
q=[r for r in read("colors-fixed") if r["n"]=="65536" and r["first"]]
x=np.arange(len(q))
y=[float(r["first"])*100 for r in q]
b.axhline(27,ls="--",lw=2,color=green)
b.text(.0,27.14,"27% limit from the two bands",color=green,size=10)
b.plot(x,y,"o-",lw=2.4,color=blue)
for i,v in enumerate(y):
    b.text(i,v-.27,f"{v:.2f}%",size=9.6,ha="center")
b.set(xlim=(-.35,3.36),ylim=(24.2,27.58),xticks=x,xticklabels=[r["order"] for r in q],
      xlabel="Filter order (largest tap delay in slots)",ylabel="Transmission in first slot (%)")
b.set_title("Fix band averages of 81% and 9%",weight="bold",size=12,loc="left",pad=12)
for ax in (a,b):
    ax.grid(axis="y",alpha=.17)
    ax.set_axisbelow(True)
fig.text(.043,.075,"Left, both rings have a round trip of eight slots. Right, a separate family of finite filters approaches the band limit.",color=gray,size=10)
fig.text(.043,.032,"Each first-slot reading uses a unit impulse. All values are calculated for causal, passive devices.",color=gray,size=10)
fig.savefig(ROOT/"colors.png",dpi=180)
