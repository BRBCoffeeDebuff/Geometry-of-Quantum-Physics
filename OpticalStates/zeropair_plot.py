"""50L. A separating case with unit directional inputs and zero pair score."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
r=read("zeropair-spectrum")[:-1]
p=read("zeropair-data")[0]
def v(k):
    return np.array([float(z[k]) for z in r])
fig,(a,b)=plt.subplots(1,2,figsize=(9.8,4.25),layout="constrained")
for key,c,label in [("central",gray,"Central"),("outer",blue,"Outer"),("nonsymmetric",orange,"Other")]:
    a.plot(v("slope"),v(key),color=c,lw=1.9,label=label)
a.set(xlim=(0,.7),ylim=(.28,.71),xlabel="Penalty for pair agreement",ylabel="Quantum spectral bound")
a.set_title("The tight quantum bound",fontsize=12,weight="bold")
a.scatter([(np.sqrt(10)-2)/3],[float(p["quantum"])],color="black",zorder=4,s=23)
a.legend(frameon=False,fontsize=9)
for i,(key,c,label) in enumerate([("quantum",blue,"Quantum"),("planar",orange,"Planar")]):
    x=float(p[key])
    b.plot([.45,x],[i,i],c=c,lw=3)
    b.scatter(x,i,color=c,s=52)
    b.text(x,i+.14,f"{x:.6f}",ha="center",color=c,weight="bold",fontsize=10)
b.set(yticks=[0,1],yticklabels=["Quantum","Planar"],xlim=(.45,.481),ylim=(-.52,1.58),
      xlabel="Maximum contrast at zero pair score")
b.set_title("A gap of 0.01215",fontsize=12,weight="bold")
b.grid(axis="x",alpha=.17)
fig.savefig(ROOT/"zeropair.png",dpi=180)
