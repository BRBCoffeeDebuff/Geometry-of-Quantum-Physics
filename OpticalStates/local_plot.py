"""Local clocks reveal crossed pads but a regular time grid has blind spots."""
import numpy as np
import matplotlib.pyplot as plt
from common import style, ROOT, read, blue, orange, gray, green, ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5))
fig.subplots_adjust(left=.14,right=.968,top=.73,bottom=.21,wspace=.33)
fig.text(.045,.91,"One clock for each pad",size=18,weight="bold")
fig.text(.045,.83,"A common shift misses every redistribution at fixed total. A regular grid of shifts can also miss a large error.",size=11)
a.set_title("Failure probability on two-arm pulses",loc="left",size=12)
data={r["rule"]:r for r in read("local-data") if r["a"]=="0.5" and r["cutoff"]=="24"}
cases=['capture','pad swap','split','hidden','borrowed']
names=['Correct','Pads swapped','Divided equally','Hidden store','Battery pays']
y=np.arange(len(cases))
a.barh(y,[100*float(data[k]["probability"]) for k in cases],color=blue,height=.55,label="Separate shifts")
a.scatter([100*float(data[k]["common"]) for k in cases],y,color=orange,marker='D',s=45,zorder=3,label="Common shift")
a.set_xlim(-1.5,36)
a.set_yticks(y,names)
a.invert_yaxis()
a.set_xlabel("Minus result or missing label (%)")
a.legend(loc='upper right',frameon=False,ncol=2,fontsize=9)
b.set_title("An error of eight steps can disappear",loc="left",size=12)
x=np.linspace(0,10,1201)
p=.5*(1-np.cos(np.outer(x,np.arange(8)*np.pi/4-np.pi)).mean(axis=1))
b.plot(x,50*(1-np.sinc(x)),color=green,label="Continuous shifts",lw=2.6)
b.plot(x,100*p,color=orange,ls="--",label="Eight shifts",lw=2.1)
b.scatter([8],[0],s=40,color=orange,zorder=3)
b.annotate("Blind spot",xy=(8,0),xytext=(5,13),arrowprops=dict(arrowstyle="->",color=ink))
b.set_xticks(np.arange(0,11,2))
b.set_xlabel("Extra energy on one pad (steps)")
b.set_ylabel("Minus result (%)")
b.set_xlim(0,10)
b.set_ylim(-3,67)
b.legend(loc='lower left',frameon=False,fontsize=9)
fig.text(.045,.036,"An external battery can reproduce the right local energies. The clock test alone cannot establish their source.",color=gray,size=10)
fig.savefig(ROOT/"local.png",dpi=180)
