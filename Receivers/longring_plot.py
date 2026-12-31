"""True, resolved, and threshold events as the ring grows."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.6,4.9))
fig.subplots_adjust(left=.06,right=.97,top=.747,bottom=.186,wspace=.26)
fig.text(.06,.91,"One visible quantum can hide a crowd of slow waves",weight="bold",size=17)
fig.text(.06,.831,"Count all harmonics at or above the instrument threshold. Keep every launch.",color=gray)
r=[s for s in read("longring-data") if int(s["K"])==16384]
x=np.array([float(v["u"]) for v in r])
for key,c,label in [("p0",gray,"Zero"),("p1",blue,"One"),("p2plus",orange,"Two or more")]:
    a.plot(x,[float(v[key]) for v in r],c=c,label=label,lw=2.4)
a.scatter([2.6487],[.8285],c=blue,s=36)
a.annotate("Peak  82.85%",(2.6487,.8285),xytext=(3.51,.89),color=blue,weight="bold",
           arrowprops=dict(arrowstyle="->",color=blue))
a.set(xlim=(0,6),ylim=(-.02,1.09),xlabel="Input energy / energy at threshold",ylabel="Probability")
a.legend(frameon=False,loc="upper center",bbox_to_anchor=(.61,1.135),ncol=3,fontsize=9,columnspacing=1.1)
r=read("longring-step")
x=np.array([int(v["K"]) for v in r])
for key,c,label in [("click",green,"Any resolved"),("p1",blue,"One resolved"),("full_one",orange,"One in total")]:
    b.semilogx(x,[float(v[key]) for v in r],".-",lw=2.4,ms=8,c=c,label=label)
b.set(xlabel="First resolved harmonic  K",ylabel="Probability at optimal input grade",ylim=(-.02,1.09))
b.legend(frameon=False,loc="center right")
fig.savefig(ROOT/"longring.png",dpi=180)
