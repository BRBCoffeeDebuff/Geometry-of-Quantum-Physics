"""49P. The auxiliary envelope and the remaining obstruction."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from tangentbox import mesh,unit
from common import ROOT,style,read,orange,green,blue,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,4.05),layout="constrained",width_ratios=[1.06,1])
g=np.deg2rad([6,30])
v,tags=mesh(g)
p=v[tags==1]
a.fill(p[:,1],p[:,0],color=orange,alpha=.14)
a.plot(p[:,1],p[:,0],color=orange,lw=1.9,marker="o",ms=6)
t=np.linspace(-.134,.134,250)
a.plot(np.sin(t),np.cos(t),color=blue,lw=2.1)
a.text(0,.9949,"Inner enclosure",ha="center",color=orange,fontsize=10)
a.set(xlabel="Transverse component",ylabel="Along the reference direction",ylim=(.9905,1.001))
a.set_title("Six degrees on either side",fontsize=12,weight="bold")
rows=read("tangentbox-data")
y=np.arange(len(rows))
b.barh(y,[100*(1-float(r["retained"])) for r in rows],height=.64,color=[orange,blue,blue,blue])
b.set_yticks(y,labels=[r["gaps"].replace(" ",", ") for r in rows])
b.invert_yaxis()
b.set(xlabel="Required dilution of the auxiliary table (%)",ylabel="Contact angles (degrees)")
b.set_title("One switch still fails",fontsize=12,weight="bold")
fig.savefig(ROOT/"tangentbox.png",dpi=180)
