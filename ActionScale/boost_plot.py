"""Exact scale symmetry has a finite-resolution loophole."""
from common import ROOT,read,style,blue,green,orange,gray
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,5.42))
fig.subplots_adjust(left=.08,right=.962,top=.70,bottom=.18,wspace=.315)
fig.text(.041,.912,"Doubling and tripling can miss a much smaller change",size=16.4,weight="bold")
fig.text(.041,.817,"A periodic response in log frequency can nearly pass both comparisons, especially for broad pulses.",color=gray)
r=read("boost-scan")
col=lambda k:np.array([float(v[k]) for v in r])
x=(col("scale")-1)*100
for k,c,l in [("fine",orange,"Narrow"),("medium",green,"Medium"),("broad",blue,"Broad")]:
    a.plot(x,col(k),lw=2.2,color=c,label=l)
a.scatter([0,x[100]],col("fine")[[0,100]],s=38,color=orange)
a.set(xlabel="Increase in center frequency (%)",ylabel="Vacuum match probability",ylim=(.27,.525),xlim=(-.04,2.68))
a.legend(loc="upper center",ncol=3,fontsize=10,frameon=False)
a.set_title("The narrow pulse exposes the ripple",size=12,pad=12)
r=read("boost-approx")
b.loglog(col("k"),col("max_change"),marker="o",color=orange,lw=2,label="Largest tripling change")
b.loglog(col("k"),col("peak_to_trough"),color=blue,lw=2.2,label="Full ripple height")
b.set(xlabel="Oscillations per octave",ylabel="Change in cost per unit action",ylim=(3e-6,1.1))
b.set_title("Exact doubling survives at every setting",size=12,pad=12)
b.legend(loc="lower left",frameon=False,fontsize=10)
fig.savefig(ROOT/"boost.png",dpi=180)
