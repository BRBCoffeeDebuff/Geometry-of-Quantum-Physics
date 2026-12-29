"""37X. How a shrinking field can leave a large offset and what resetting loses."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray,green

style(plt)
d=read("gated-data")
l,s,e,r=[[float(v[z]) for v in d] for z in ("log_extent","raw","field_energy","trace_action")]
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.6),layout="constrained",width_ratios=[1.35,1])
a.plot(l,r,color=blue,marker=".",label="Action of first input")
a.plot(l,s,color=orange,marker="o",label="Area in the gate")
a.axhline(0,color=green,ls="--",lw=2,label="Whole area")
a.set(xscale="log",xticks=[.5,2,10,40,160],xticklabels=["0.5","2","10","40","160"],
      xlabel="Logarithm of outer to inner duration",ylabel="Action units",ylim=(-.06,1.32))
a.set_title("Extending the baseline",loc="left",pad=10)
a.legend(frameon=False,loc="upper left",fontsize=10)
b.set_aspect("equal")
b.set(xlim=(-.28,1.28),ylim=(-.18,1.18),xticks=[0,1],yticks=[0,1],xlabel="First primitive",ylabel="Second primitive")
b.fill([0,1,1,0],[0,0,1,1],color="#e4f2ef")
for i,((x,y),(u,v)) in enumerate(zip([(0,0),(1,0),(1,1),(0,1)],[(1,0),(1,1),(0,1),(0,0)])):
    b.annotate("",(u,v),(x,y),arrowprops={"arrowstyle":"-|>","color":blue if i%2==0 else orange,"lw":2.5,"mutation_scale":17})
b.text(.5,.60,"Whole area  =  1",ha="center",weight="bold",color=green)
b.text(.5,.39,"Four local resets\n give 0",ha="center",va="center")
b.set_title("What resetting loses",loc="left",pad=10)
fig.savefig(ROOT/"gated.png",dpi=180)
