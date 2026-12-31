"""44J. The phase pointer, fraction in a port and a calibrated blank event."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.25),gridspec_kw={"width_ratios":[1.6,1]})
rows = read("armclock-scan")
x = np.degrees([float(r["phi"]) for r in rows])
for col,key,lab,ls in [(blue,"clock","Squared mean pointer","-"),
         (orange,"fraction","Classical fraction back","-"),(green,"blank","Classical return within 1%","-"),
         (gray,"two","Two-unit quantum return","--")]:
    a.plot(x,[float(r[key]) for r in rows],color=col,lw=2.1,ls=ls,label=lab)
a.set(xlabel="Phase turn (degrees)",xticks=np.arange(7)*60,xlim=(0,360),ylim=(-.05,1.08))
a.axvline(180,color=gray,ls=":",lw=.9)
a.set_title("One sweep at 70/30",weight="bold",fontsize=12,loc="left")
a.legend(loc="upper center",bbox_to_anchor=(.5,.97),frameon=False,fontsize=9)
v=[1.,.16,0.,.0256]
b.bar(range(4),v,color=[blue,orange,green,gray],width=.63)
b.set_xticks(range(4),["Mean\nsquared","Wave\nfraction","Classical\nblank","Quantum\nreturn"],fontsize=9)
b.set(ylim=(0,1.15),yticks=(0,.5,1.))
b.set_title("After half a cycle",weight="bold",fontsize=12,loc="left")
for i,y in enumerate(v):
    b.text(i,y+.025,f"{100*y:g}%",ha="center",weight="bold",fontsize=10)
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"armclock.png",dpi=180)
