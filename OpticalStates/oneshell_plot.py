"""46F. Boundary ambiguity for mixtures and cost even for pure states."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,ink,gray,orange,blue,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.9))
data=read("oneshell-data")
for s,col in [(1.,blue),(1.6,orange)]:
    samples=[i for i in data if float(i["t"])==s]
    x=[float(i["x"]) for i in samples]
    for k,ls in [('a','-'),('b','--')]:
        y=[float(i["mix_"+k]) for i in samples]
        if s==1 and k=='b':
            continue
        title="Both mixtures at 1" if s==1 else f"Mixture {k.upper()} at 1.6"
        a.plot(x,100*np.array(y),ls=ls,lw=2.5,c=col,label=title)
a.set(xlim=(0,1),ylim=(0,24),xlabel="Fraction of reference power in path one",
      ylabel="Both detectors quiet (%)")
a.set_title("Two mixtures agree at every split",fontsize=12,weight="bold",loc="left")
a.legend(frameon=False,fontsize=10,loc="upper center")
cost=read("oneshell-cost")[:14]
n=[int(i["n"]) for i in cost]
b.plot(n,[float(i["fixed_log10"]) for i in cost],c=orange,lw=2.3,label="Lower bound at strength 1")
for k,col,ls,title in [('necessary',blue,'-','Lower bound with tuning'),('sufficient',green,'--','Enough with one tuned setting')]:
    b.plot(n,np.log10([float(i[k]) for i in cost]),c=col,lw=2.2,ls=ls,label=title)
b.set(xlim=(3,32),ylim=(0,39),xticks=[4,8,12,16,20,24,28,32],xlabel="Excitations in the higher component",
      ylabel="Launches for 1% error or less")
b.set_yticks([0,3,6,12,18,24,30,36],["1"]+[r"$10^{"+str(i)+r"}$" for i in (3,6,12,18,24,30,36)])
b.set_title("Even pure states can hide their sign",fontsize=12,weight="bold",loc="left")
b.legend(frameon=False,fontsize=9.4,loc="upper left")
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"oneshell.png",dpi=180)
