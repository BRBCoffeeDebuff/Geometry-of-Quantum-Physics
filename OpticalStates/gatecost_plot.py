"""39Q. Show a detector weight and how the observation interval changes precision."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.85),gridspec_kw={"width_ratios":[1,1.24]})
fig.subplots_adjust(top=.729,bottom=.216,left=.073,right=.958,wspace=.305)
fig.text(.036,.909,"The quiet part of the recording helps",weight="bold",fontsize=19)
fig.text(.036,.836,"The pulse reverses halfway through. Measuring only during the pulse retains 72.13% of the information about its signed strength.",color=gray,fontsize=10.9)
rows=read("gatecost-shape")
t=np.array([float(r["t"]) for r in rows])
a.plot([0,.5,.5,1],[-1,-1,1,1],color=gray,lw=1.6,ls="--")
a.axhline(0,lw=.6,color=gray)
a.fill_between(t,0,[float(r["ideal"])*4 for r in rows],color=blue,alpha=.10)
a.plot(t,[float(r["ideal"])*4 for r in rows],lw=2.2,color=blue)
a.text(.11,-1.2,"Signal",color=gray,weight="bold",fontsize=10)
a.annotate("Best weight",xy=(.62,.63),xytext=(.105,.55),color=blue,weight="bold",fontsize=10,
           arrowprops=dict(arrowstyle="->",color=blue))
a.set(xlim=(-.025,1.025),ylim=(-1.3,1.3),xticks=[0,.25,.5,.75,1],yticks=[-1,0,1],
      xlabel="Time in pulse durations",ylabel="Field and scaled weight")
a.set_title("Read one weighted total",weight="bold",pad=13,fontsize=12.5)
rows=read("gatecost-curve")
s=[float(r["extra"]) for r in rows]
b.axhline(float(rows[0]["limit"])*100,lw=1,ls="--",color=gray)
for k,c in [("balanced",green),("early",orange)]:
    b.plot(s,[100*float(r[k]) for r in rows],color=c,lw=2.4)
b.text(1.45,94.3,"Equal time on both sides",color=green,weight="bold",fontsize=10)
b.text(1.58,85.1,"Extra time on one side",color=orange,weight="bold",fontsize=10)
b.text(2.57,92.9,"Limit 92.15%",color=gray,fontsize=9.6)
b.scatter([0,3,4],[72.13475,98.8548,90.881],color=[blue,green,orange],zorder=5,s=34)
b.set(xlim=(-.08,4.1),ylim=(69,101),xticks=range(5),yticks=[70,80,90,100],ylabel="Information retained (%)",
      xlabel="Extra time in pulse durations")
b.set_title("Choose when to listen",weight="bold",pad=13,fontsize=12.5)
fig.text(.04,.058,"The information is Fisher information for a coherent displacement. Time after the pulse can help an estimate only if the answer can wait.",color=gray,fontsize=10)
fig.savefig(ROOT/"gatecost.png",dpi=180)
