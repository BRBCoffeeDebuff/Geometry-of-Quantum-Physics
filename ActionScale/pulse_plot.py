"""A pure covariant pulse family can disguise its nonlinearity."""
from common import ROOT,read,style,blue,green,orange,gray
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.2))
fig.subplots_adjust(left=.077,right=.966,top=.70,bottom=.166,wspace=.29)
fig.text(.043,.905,"A moving pulse can pass every fixed-shape weak test",size=16.2,weight="bold")
fig.text(.043,.814,"Both preparations have one lowest-energy state. Making a pulse narrower can expose the difference.",color=gray)
col=lambda rows,k:np.array([float(t[k]) for t in rows])
r=read("pulse-data")
x=col(r,"a")
a.plot(x,col(r,"ordinary"),lw=2.5,color=blue,label="Linear preparation")
a.plot(x,col(r,"nonlinear"),lw=2.5,color=orange,label="Circular component")
a.scatter([2],[float(r[15]["four"])],s=55,zorder=3,color=green,label="Four unit tests together")
a.set(xlabel="Peak of the triangular pulse",ylabel="Match probability against silence",ylim=(-.01,1.04))
a.set_title("Double the pulse or repeat four times?",size=12,pad=12)
a.legend(loc="upper right",frameon=False,fontsize=10)
r=read("pulse-squeeze")
for m,c,l in [("fixed_shape",blue,"Lower amplitude"),("compressed",orange,"Shorter duration")]:
    u=[v for v in r if v["kind"]==m]
    b.plot(col(u,"norm"),col(u,"ratio"),marker="o",ms=4,lw=2.3,color=c,label=l)
b.set_xscale("log")
b.set(ylim=(.78,1.025),xlabel="Pulse norm  (weaker to the left)",ylabel="Cost divided by squared pulse norm")
b.set_title("Two ways of approaching silence",size=12,pad=12)
b.legend(loc="center left",frameon=False,fontsize=10)
fig.savefig(ROOT/"pulse.png",dpi=180)
