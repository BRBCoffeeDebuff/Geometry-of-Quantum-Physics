"""How precise must measurements on one reference be?"""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.9,4.95))
fig.subplots_adjust(left=.08,right=.968,top=.765,bottom=.18,wspace=.275)
fig.suptitle("How much could one reference miss?",x=.035,y=.96,ha="left",weight="bold",fontsize=17)
r = read("boundary-phase")
x = [float(v["phase_pi"]) for v in r]
a.plot(x,[100*float(v['plus']) for v in r],lw=2.6,c=blue,label='Targeted signal')
a.axhline(50,c=gray,ls="--",label="Phase erased")
a.set(ylim=(12,88),xlim=(-.035,1.035),xlabel="Phase on one pattern (half-turns)",ylabel="Plus reading (%)")
for i,t in [(0,"77.64%"),(-1,"22.36%")]:
    y = 100*float(r[i]['plus'])
    a.plot(x[i],y,'o',color=blue)
    a.annotate(t,(x[i],y),(5,4) if i==0 else (-53,-12),textcoords="offset points",color=blue,weight="bold")
a.legend(loc="lower left",frameon=False,fontsize=9)
a.set_title("A    One excitation at harmonic 12",loc="left",weight="bold",pad=13)
for kind,c,lab in [('thermal1.0',orange,'Thermal pair'),('power',blue,'Power-law pair')]:
    r = [v for v in read("boundary-bounds") if v['source']==kind]
    x = [float(v['log_inverse'])/np.log(10) for v in r]
    y = [100*float(v['signal']) for v in r]
    z = [100*float(v['upper']) for v in r]
    b.fill_between(x,y,z,alpha=.14,color=c)
    b.plot(x,y,color=c,marker=".",lw=2,label=lab)
    b.plot(x,z,color=c,lw=1.1,ls="--")
b.set(xlabel="Precision on the pair (decimal digits)",ylabel="Probability gap (percentage points)",xlim=(2,66),ylim=(0,103))
b.legend(frameon=False,loc="upper right",fontsize=9)
b.text(63,46,"Dashed line is an upper bound\nSolid line is an example",ha="right",fontsize=9,color=gray)
b.set_title("B    A signal of mean energy one",loc="left",weight="bold",pad=13)
fig.savefig(ROOT/"boundary.png",dpi=180)
