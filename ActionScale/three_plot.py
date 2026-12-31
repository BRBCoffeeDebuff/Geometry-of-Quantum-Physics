"""The virtual prefix and the effect of the complex overlap in the test."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.6,5.3))
fig.subplots_adjust(left=.075,right=.96,top=.70,bottom=.18,wspace=.30)
fig.text(.043,.91,"Two real preparations and a third one used only in the proof",weight="bold",size=16.4)
fig.text(.043,.82,"The prefix agrees with the full pulse up to the first deadline. The comparison uses both readings from each launch.",color=gray)
t=np.linspace(-1.2,1.34,1001)
q=.5*np.sqrt(1.5)*np.maximum(1-abs(t),0)
a.plot(t,q,color=blue,lw=3,label="Full pulse")
a.plot(t,np.zeros_like(t),color=gray,lw=3,label="Vacuum")
a.plot(t[t<0],q[t<0],color=orange,lw=2.4,ls="--",label="Virtual prefix")
a.plot(t[t>0],np.zeros(sum(t>0)),color=orange,lw=2.4,ls="--")
a.vlines(0,0,.5*np.sqrt(1.5),color=orange,lw=1.6,ls=":")
a.annotate("A sharp cut here would\nrequire infinite energy",xy=(0,.36),xytext=(-1.14,.55),
           arrowprops=dict(arrowstyle="->",color=gray),color=gray,size=9.6)
a.set(xlim=(-1.2,1.34),ylim=(-.06,.72),xlabel="Time relative to the first deadline",ylabel="Action coordinate")
a.legend(frameon=False,loc="upper right",fontsize=9.4)
a.set_title("Only the blue and gray inputs are sent",pad=12,size=12)
r=[x for x in read("three-data") if x["h"]=="0.5" and x["step"]=="0.25"]
x=np.array([float(t["L"]) for t in r])
gap=np.array([float(t["gap"]) for t in r])
without=gap-2*x*np.exp(-1/16)*np.sin((4*np.log(2)-1)/(8*np.pi))
b.axhline(0,color=ink,lw=1)
b.fill_between([-.01,.26],0,.009,color=green,alpha=.065)
b.plot(x,gap,"o-",lw=2,color=green,label="With the phase")
b.plot(x,without,"o--",lw=1.8,color=gray,label="With the phase set to zero")
b.set(xlabel="Weight on the imaginary overlap",ylabel="Quantum lower bound minus classical score",
      xlim=(-.01,.26),ylim=(-.041,.009))
b.set_xticks(x,labels=["0","1/16","1/8","3/16","1/4"])
b.text(.004,.0057,"Separated",color=green,fontsize=10)
b.legend(frameon=False,loc="lower left",fontsize=9.5)
b.set_title("A positive gap rules out a common record",pad=12,size=12)
fig.savefig(ROOT/"three.png",dpi=180)
