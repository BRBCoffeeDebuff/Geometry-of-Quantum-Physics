"""30M. Coverage of analyzer space and the cost of not knowing efficiency."""
from common import ROOT,read,style,ink,blue,green,orange,gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.7))
g=read("triple-data")
names=["one","two","tilted","weighted","cartesian","tetrahedron"]
vals=[100*float(next(t["min_both"] for t in g if t["axes"]==name and t["n"]=="2"
                     and t["eta"]=="1")) for name in names]
bars=a.barh(range(6),vals,color=[gray,gray,blue,blue,green,green],height=.65)
a.bar_label(bars,labels=[f"{v:.1f}" if v>.001 else "0" for v in vals],padding=4,fontsize=10)
a.set(yticks=range(6),yticklabels=["One axis","Two axes","Tilted triple","Unequal weights",
               "Three at 90°","Tetrahedron"],xlim=(0,40),ylim=(5.6,-.6),
      xlabel="Fewest double clicks per 100 launches")
a.set_title("What can two photons hide?",loc="left",fontweight="bold",pad=13)
s=np.linspace(0.,1.,500)
v=np.where(s<2/3,(2-s)**2/(8*np.maximum(1-s,.0001)),s)
b.plot(s,s,"--",color=gray,lw=1.4,label="No loss")
b.fill_between(s,s,v,color="#f6e2da")
b.plot(s,v,color=orange,lw=2.7,label="Best score with loss")
r=read("triple-loss")
b.scatter([float(t["single"]) for t in r],[float(t["grid"]) for t in r],s=23,
          color=ink,zorder=4,label="Numerical search")
b.annotate("Two can look like one",(.07,.33),color=orange,fontsize=10)
b.set(xlim=(-.01,1.02),ylim=(-.01,1.02),xlabel="Fraction with exactly one photon at input",
      ylabel="Any click minus 3 × both")
b.legend(loc="lower right",frameon=False,fontsize=10)
b.set_title("When efficiency is unknown",loc="left",fontweight="bold",pad=13)
fig.subplots_adjust(left=.134,right=.975,wspace=.30,bottom=.185,top=.86)
fig.savefig(ROOT/"triple.png",dpi=180)
