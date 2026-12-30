"""47P. A perfect separated reading and its sensitivity to measurement noise."""
from common import ROOT,style,read,blue,orange,green,gray
from wavecall import density,lowest
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.55))
x=np.linspace(-1,1,501)
f=density(2)
for shift,c in [(-1,blue),(1,orange)]:
    y=[f(z) for z in x]
    a.fill_between(x+shift,y,color=c,alpha=.12)
    a.plot(x+shift,y,c=c,lw=2.4)
a.axvline(0,c=gray,lw=1,ls=":")
a.set(xlabel="Read position after opposite shifts",ylabel="Probability density",ylim=(0,1.2))
a.set_title("With an ideal reading the waves just touch",weight='bold',loc='left',fontsize=11.6)
for i,c,label in [(-1,blue,"Minus"),(1,orange,"Plus")]:
    a.text(i,1.086,label,ha='center',color=c,weight="bold",fontsize=10)
rows=[r for r in read("wavecall-noise") if float(r["sd"])<=.35]
x=[float(r["sd"]) for r in rows]
for key,c,l in [("wave",blue,"Confined wave"),("gaussian",green,"Squeezed Gaussian")]:
    b.plot(x,[100*float(r[key]) for r in rows],c=c,lw=2.4,label=l)
    b.scatter([.2],[100*float(rows[40][key])],s=28,c=c,zorder=4)
b.axvline(.2,ls=':',c=gray,lw=1)
b.set(xlabel="Readout noise standard deviation",ylabel="Wrong signs per hundred starts",ylim=(0,2.35),xlim=(0,.35))
b.set_title("The preferred wave changes with noise",weight='bold',loc='left',fontsize=11.6)
b.legend(loc="upper left",frameon=False,fontsize=10)
fig.tight_layout(pad=1.45)
fig.savefig(ROOT/"wavecall.png",dpi=180)
