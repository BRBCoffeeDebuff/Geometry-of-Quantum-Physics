"""45D. A false nearly additive edge and a matched-endpoint experiment."""
import matplotlib.pyplot as plt
import numpy as np
from common import style,read,gray,blue,orange,green,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.35,4.55))
s=read("thirdbeam-data")
get=lambda k:np.array([float(r[k]) for r in s])
for k,c,name in [("one",blue,"One excitation"),("coherent",orange,"Coherent pulse"),("edge",green,"Steep edge")]:
    a.plot(get("s"),get(k),color=c,lw=2,label=name)
    a.plot([.5],[get(k)[500]],"o",color=c)
a.axvline(.5,color=gray,lw=.9,ls=":")
a.set(xlabel="Squared magnitude of the combined wave",ylabel="Selected click probability",xlim=(0,1),ylim=(-.05,1.06))
a.legend(frameon=False,fontsize=9,loc="upper left")
a.set_title("Same endpoints, different halfway readings",weight="bold",loc="left",fontsize=12)
s=read("thirdbeam-edge")
b.loglog(get("k"),get("aligned"),color=blue,marker="o",label="Aligned, full strength")
b.loglog(get("k"),get("upper"),color=gray,ls="--",label="Cancellation, upper bound")
b.loglog(get("k"),get("grid_peak"),color=green,marker="s",label="Cancellation, sampled")
b.set(xlabel="Steepness of the edge",ylabel="Absolute third difference (ideal)",ylim=(1.e-5,2.))
b.legend(frameon=False,fontsize=9,loc="lower left")
b.set_title("Cancellations can miss the steep edge",weight="bold",loc="left",fontsize=12)
for ax in (a,b):ax.grid(alpha=.14)
fig.tight_layout(pad=1.2,w_pad=1.7)
fig.savefig(ROOT/"thirdbeam.png",dpi=180)
