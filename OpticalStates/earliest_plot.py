"""38A. A sharp time bound and finite variational upper estimates."""
from common import ROOT,read,style,blue,green,orange,gray
from earliest import first,A
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.55),layout="constrained")
c=np.r_[np.linspace(0,.99,201),1-10.**(-np.linspace(2.1,13,180))]
y=np.array([first(1,x)/A for x in c])
a.fill_between(c,0,y,color="#e2eef7")
a.plot(c,y,color=blue,lw=2.3,label="Earliest possible")
a.plot(c,y/4,color=green,lw=2,label="Same receiver, half-lobe delay")
a.plot([.95,.95],[0,.30566856],ls=":",color=gray)
a.scatter(.95,.30566856,color=blue,s=44,zorder=3)
a.annotate("30.57%",(.95,.30566856),xytext=(.61,.324),color=blue,
           arrowprops=dict(arrowstyle="->",color=blue))
a.set(xlim=(0,1.015),ylim=(0,1.02),xlabel="Oriented comparison as a fraction of the ideal",
      ylabel="Action fraction through first lobe")
a.set_title("A faster record costs phase accuracy",loc="left",pad=12)
a.legend(frameon=False,fontsize=10,loc="upper left")
grid=[r for r in read("earliest-grid") if r["c"]=="0.95" and r["log_extent"]=="16"]
x=[int(r["dimension"]) for r in grid]
u=np.array([float(r["upper"]) for r in grid])*100
b.plot(x,u,"o-",color=orange,lw=2,label="Upper estimate from trial continuations")
b.axhline(100*first(1,.95)/A,color=blue,lw=2,ls="--",label="Sharp maximum from the filter")
b.set(xscale="log",xticks=x,xticklabels=[str(j) for j in x],xlabel="Number of intervals in a trial continuation",
      ylabel="Upper bound at 95% phase accuracy (%)",ylim=(30.51,31.10))
b.minorticks_off()
b.set_title("Independent check by minimization",loc="left",pad=12)
b.legend(frameon=False,fontsize=10,loc="upper right")
fig.savefig(ROOT/"earliest.png",dpi=180)
