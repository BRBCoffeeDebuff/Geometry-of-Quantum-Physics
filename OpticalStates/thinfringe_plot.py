"""47I. Visibility hierarchy at fixed local noise."""
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
import numpy as np
style(plt)
data=read("thinfringe-data")
N=np.array([int(r["N"]) for r in data])
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.6))
for key,c,l in [('log_weak',blue,'Upper bound from variance'),('log_variance_only',green,'Rare shared squeezing')]:
    a.loglog(N,np.exp([float(r[key]) for r in data]),lw=2,c=c,label=l)
for key,c,l in [('log_thermal',blue,'Restriction from thermal tails'),
                ('log_rare',green,'Rare packet with thermal marginals'),
                ('log_gaussian',orange,'Gaussian separability restriction')]:
    b.loglog(N,[-float(r[key]) for r in data],lw=2.2,c=c,label=l)
a.set(ylabel="Visibility",xlabel="Number of receivers")
b.set(ylabel="Negative log visibility",xlabel="Number of receivers")
a.set_title("Local variance allows a slow decline",loc="left",weight="bold",fontsize=11.8)
b.set_title("Exactly thermal receivers change the scale",loc="left",weight="bold",fontsize=11.5)
a.legend(frameon=False,fontsize=9,loc='lower left')
b.legend(frameon=False,fontsize=9,loc="upper left")
fig.tight_layout(pad=1.45)
fig.savefig(ROOT/"thinfringe.png",dpi=180)
