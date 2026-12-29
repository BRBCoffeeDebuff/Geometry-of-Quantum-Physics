"""37W. Show the universal timing bound and the separate causal family."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray,green

style(plt)
d=read("deadline-data")
n,c,s=[np.array([float(r[k]) for r in d]) for k in ("stages","phase","first_fraction")]
ref=float(read("deadline-test")[0]["analytic_reference"])
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.7),layout="constrained")
x=np.linspace(.9,1,300)
a.fill_between(x,0,1-x*x,color="#dfebf7")
a.plot(x,1-x*x,color=blue,lw=2.5)
a.plot(.99,.0199,"o",color=blue)
a.plot([.99,.99],[0,.0199],ls=":",color=gray)
a.annotate("At 99%, at most 1.99%",(.99,.0199),xytext=(.961,.078),color=blue,
           arrowprops={"arrowstyle":"->","color":blue})
a.axhline(ref,color=orange,ls="--")
a.text(.958,ref+.006,"Offline reference   10.33%",color=orange)
a.text(.905,.028,"Allowed for a\ncausal receiver",color=blue)
a.set(xlim=(.9,1),ylim=(0,.205),ylabel="Fraction recorded by the cut",
      xlabel="Fraction of the oriented area recovered")
a.set_title("A deadline test on a rotated pulse",loc="left",pad=13)
b.plot(n,c,"o-",lw=2,color=green,label="Phase fraction on any pulse")
b.plot(n,s,"o-",lw=2,color=blue,label="Action through the first lobe")
b.set(xscale="log",xticks=[1,4,16,64,256,1024,4096],xticklabels=[1,4,16,64,256,1024,4096],
      ylim=(0,1.05),xlabel="Stages at each decay rate",ylabel="Fraction of full value")
b.legend(frameon=False,fontsize=10,loc="center right")
b.set_title("A separate test on a two-lobed pulse",loc="left",pad=13)
fig.savefig(ROOT/"deadline.png",dpi=180)
