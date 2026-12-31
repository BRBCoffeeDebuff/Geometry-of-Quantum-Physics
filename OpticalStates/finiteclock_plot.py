"""46Y. A sufficient grid size and a specified fault."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.75,4.6))
for n,c in [(2,blue),(3,green),(49,orange)]:
    r=[v for v in read("finiteclock-data") if int(v['paths'])==n]
    a.loglog([float(x['n']) for x in r],[float(x['weight']) for x in r],lw=2.2,c=c,label=str(n)+" paths")
a.axhline(1,ls=":",c=gray)
a.text(15,.12,"Proof works below 1",color=gray,fontsize=10)
a.legend(loc="upper right",frameon=False)
a.set(xlabel="Settings per profile",ylabel="Fraction of error allowed by interpolation",
      xlim=(10,1.e16),ylim=(1.e-4,2.e5))
a.set_title("A finite guarantee can be expensive",loc="left",weight="bold",fontsize=11.8)
for q,c,title in [(1,blue,"Matched at 0.1 rad"),(2,orange,"Matched at a quarter turn")]:
    r=[v for v in read("finiteclock-fault") if (float(v['q'])<1)==(q==1)]
    b.semilogx([float(x['n']) for x in r],[float(x['miss'])*1.e6 for x in r],
               c=c,label=title,marker='o',lw=2)
b.axhline(200,ls=":",color=gray)
b.text(10000,207,"Calibration bias",color=gray,fontsize=10)
b.set(xlabel="Settings per profile",ylabel="Predicted misses per million launches",
      ylim=(-12,255))
b.legend(loc="lower right",frameon=False)
b.set_title("More settings need not expose more faults",loc="left",weight="bold",fontsize=11.8)
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"finiteclock.png",dpi=180)
