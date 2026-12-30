"""46V. Distinct devices and repeating an exposure on a fixed device."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,gray,orange,green
from shortmask import w
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.85,4.66))
q=np.geomspace(.001,np.pi/2,200)
a.loglog(q,1+np.sqrt(2)*(2*np.pi-w)/q,c=blue,lw=2.4)
rows=[r for r in read('shortmask-data') if float(r['q'])<2]
a.scatter([float(i['q']) for i in rows],[float(i['peak']) for i in rows],s=32,c=blue)
a.set(xlabel="Chosen target phase in radians",ylabel="Largest energy in target units")
a.set_title("Every chosen duration has a look-alike",loc="left",weight="bold",fontsize=11.5)
a.text(.0017,17,"Each device passes perfectly.\nIts mean stays below one.",fontsize=10)
for Q,c,label in [(np.pi/2,blue,"Quarter turn"),(.25,green,"0.25 radians"),(.01,orange,"0.01 radians")]:
    ss=[z for z in read('shortmask-scan') if abs(float(z['q'])-Q)<1.e-8 and float(z['fraction'])>=.01]
    b.semilogy([float(i['fraction']) for i in ss],[float(i['miss']) for i in ss],c=c,lw=2.3,label=label)
b.axhline(.0002,c=gray,ls=":",lw=1.5)
b.text(.02,.000253,"Example bias",color=gray,fontsize=9)
b.set(xlim=(0,1),ylim=(1.e-8,.021),xlabel="Fraction of the original duration",ylabel="Optical failure probability")
b.legend(loc='lower center',frameon=False,fontsize=9,ncol=2)
b.set_title("Repeat on the same device at a new duration",loc='left',weight="bold",fontsize=11.5)
fig.tight_layout(pad=1.3,w_pad=2.4)
fig.savefig(ROOT/"shortmask.png",dpi=180)
