"""45Z. Read the upper boundary of two return probabilities at fixed third."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,blue,green,orange,gray,read
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.85))
t=np.linspace(0,1,900)
c=t*t
w=27/16
m=np.where(c<=16/81,1+w*c,2*np.sqrt(t))
a.fill_between(c,m,1+t,alpha=.15,color=orange)
a.plot(c,1+t,c=orange,lw=2.5,label="Balanced input after filtering")
a.plot(c,m,c=blue,lw=2.5,label="Maximum for mixtures of histories")
a.plot(c[c<=.26],1+w*c[c<=.26],ls=":",lw=1.7,c=gray)
a.scatter([(8/27)**2,.36],[1+8/27,1.6],c=orange,zorder=5)
a.vlines((8/27)**2,1+4/27,1+8/27,lw=2,color=gray)
a.annotate("Gap of 4/27",xy=((8/27)**2,1.217),xytext=(.29,1.16),
           arrowprops=dict(arrowstyle="->",color=gray),color=gray,fontsize=10)
a.set(xlabel="Match between the two outputs  C",ylabel="Sum of matches to the input  A + B",xlim=(0,1),ylim=(.98,2.03))
a.legend(frameon=False,fontsize=9.6,loc="lower right",bbox_to_anchor=(1,.03))
a.set_title("Can one distance fit three matches?",loc="left",weight="bold",fontsize=12)
s=np.linspace(.0001,1,999)
v=2*s/(1+s*s)
b.plot(s,1+v-w*v*v,c=orange,lw=2.5,label="Filter score")
b.axhline(1,color=blue,lw=2,label="History limit")
b.fill_between(s,1,1+v-w*v*v,where=(v<1/w),color=orange,alpha=.15)
d=[r for r in read("threewaves-data") if r["p"]=="0.5"]
b.scatter([float(r["s"]) for r in d],[float(r["weighted"]) for r in d],color=orange,s=29,zorder=4)
b.annotate("Largest score at 15.16%",xy=(.15155,1+4/27),xytext=(.32,1.19),
        color=orange,arrowprops=dict(arrowstyle="->",color=orange),fontsize=10)
b.set(xlabel="Power transmitted by one dimmer  s",ylabel="Score  A + B − (27/16) C",xlim=(0,1),ylim=(.25,1.27))
b.legend(frameon=False,fontsize=10,loc="lower left")
b.set_title("A single score works over a shorter range",loc="left",weight="bold",fontsize=12)
for ax in (a,b):
    ax.grid(alpha=.13)
fig.tight_layout(pad=1.3,w_pad=2)
fig.savefig(ROOT/"threewaves.png",dpi=180)
