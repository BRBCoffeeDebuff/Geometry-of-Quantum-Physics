"""Different energy labels coincide at resonance and conceal the calibration error."""
from common import ROOT,read,style,blue,green,gray,orange,ink
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.65,4.95))
fig.subplots_adjust(left=.071,right=.978,top=.78,bottom=.16,wspace=.34)
fig.text(.049,.92,"What a single clock can miss",fontsize=17,weight="bold")
a.set_title("Two ways to spend two units",loc="left",fontsize=12,pad=14)
for j in range(3):
    for i in range(5):
        e=i+2*j
        c=orange if e==2 else green if e==3 else "#d0dfe4"
        a.scatter([i],[j],s=530,c=c,edgecolor="white",zorder=3)
        a.text(i,j,str(e),weight="bold",color="white" if e in (2,3) else ink,ha="center",va="center")
for xs,ys,col in [([0,2],[1,0],orange),([1,3],[1,0],green)]:
    a.plot(xs,ys,lw=2,ls="--",color=col,zorder=1)
a.set(xlim=(-.5,4.5),ylim=(-.5,2.5),xticks=range(5),yticks=range(3),xlabel="Units in the slow mode",ylabel="Units in the fast mode")

b.set_title("Change only the phase of the fast mode",loc="left",fontsize=12,pad=14)
rows=read("tones-phase")
t=np.array([float(d["t"]) for d in rows])/np.pi
y=np.array([float(d["vac"]) for d in rows])
b.axhline(100*np.exp(-.5),lw=2,c=blue,ls="--",label="Ordinary pair")
b.plot(t,100*y,c=green,lw=2.4,label="Hidden link")
b.scatter([0,1,2],100*y[[0,40,80]],c=green,s=35,zorder=3)
b.set(xlim=(-.045,2.045),ylim=(59.12,60.91),xticks=[0,.5,1,1.5,2],
      xticklabels=["0","π/2","π","3π/2","2π"],xlabel="Phase change",ylabel="Vacuum probability (%)")
b.annotate("59.39%",xy=(1,y[40]*100),xytext=(.82,59.19),color=green)
b.legend(loc="upper center",bbox_to_anchor=(.5,.87),frameon=False,fontsize=10,ncol=1)
b.grid(axis="y",alpha=.16)
fig.savefig(ROOT/"tones.png",dpi=180)
