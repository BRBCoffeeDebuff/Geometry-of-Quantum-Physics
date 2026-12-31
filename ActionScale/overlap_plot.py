"""The causal distance and finite measurement profile."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.3),gridspec_kw=dict(width_ratios=[1,1]))
fig.subplots_adjust(left=.073,right=.96,top=.715,bottom=.17,wspace=.3)
fig.text(.043,.91,"How different can two histories look by the deadline?",weight="bold",size=17)
fig.text(.043,.82,"A smaller overlap makes the records easier to distinguish. Each deadline allows its own measurement.",color=gray)
col=lambda records,key:np.array([float(r[key]) for r in records])
curve=read("overlap-curve")
t=col(curve,"T")
a.axvspan(0,2,color=blue,alpha=.075,lw=0)
a.plot(t,col(curve,"overlap"),lw=2.5,color=blue,label="Ideal measurement")
a.plot(t,col(curve,"attenuated"),lw=2,color=orange,label="64% transmission")
c=[r for r in read("overlap-data") if r["name"]=="bipolar"]
a.scatter(col(c,"T"),col(c,"finite_overlap"),facecolor="white",edgecolor=green,lw=1.7,
          label="Finite voltage meter",zorder=4)
a.set(xlim=(0,6),ylim=(.35,1.03),xlabel="Deadline in pulse time units",ylabel="Minimum squared overlap")
a.set_title("A coherent pulse compared with vacuum",size=12,pad=11)
a.legend(frameon=False,loc="upper right",fontsize=10)
a.text(.7,.376,"Pulse",color=gray,size=10)
a.annotate(".4434",xy=(2,.4434),xytext=(2.55,.486),color=ink,arrowprops=dict(arrowstyle="->",color=ink))
r=read("overlap-smear")
s=np.r_[-14,col(r,"center"),2.]
w=np.r_[0,col(r,"coefficient"),0.]
b.axhline(0,color=gray,lw=.7)
b.axvspan(0,2,color=blue,alpha=.075,lw=0)
b.plot(s,w,color=green,lw=2)
b.axvline(2,color=gray,ls="--",lw=1)
b.text(1.85,.7,"End",ha="right",color=gray,size=10)
b.set(xlim=(-5,2.3),ylim=(-.45,.9),xlabel="Time relative to pulse start",ylabel="Weight applied to the signed field")
b.set_title("A single quadrature for the deadline at 2",size=12,pad=11)
b.annotate("The meter also uses\nthe earlier quiet interval",xy=(-1.8,np.interp(-1.8,s,w)),
           xytext=(-4.67,.50),color=gray,arrowprops=dict(arrowstyle="->",color=gray))
b.text(-4.68,-.33,"Weights start at −14",size=10,color=gray)
fig.savefig(ROOT/"overlap.png",dpi=180)
