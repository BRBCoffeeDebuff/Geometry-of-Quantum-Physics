"""Correlation can change with fixed marginals. Faithful sources can be unstable."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.7,4.85))
fig.subplots_adjust(left=.079,right=.972,top=.75,bottom=.17,wspace=.34)
fig.suptitle("What can an untouched reference tell us?",x=.034,y=.955,ha="left",weight="bold",fontsize=17)
rows = read("device-data")
ticks = np.arange(3)
for j,(tag,c,label) in enumerate([('local_plus',blue,'Local +'),('remote_plus',green,'Remote +'),('pp',orange,'Both +')]):
    a.bar(ticks+(j-1)*.25,[100*float(r[tag]) for r in rows],width=.22,color=c,label=label)
a.set(ylim=(0,61),ylabel="Fraction of launches (%)")
a.legend(frameon=False,loc="upper center",ncol=3,fontsize=9,columnspacing=1.2)
a.set_xticks(ticks,['Identity','Nonlinear\ndevice first','Reference\nread first'],fontsize=10)
a.set_title("A    The separate rates miss a change",loc="left",weight="bold",pad=14)
rows = [r for r in read("device-flip") if r['x']=="0.5"]
for tag,c,label in [('signal_distance',green,'A signal of mean one'),('probe_distance',blue,'The reference pair')]:
    b.semilogy([int(r["n"]) for r in rows],[float(r[tag]) for r in rows],
               lw=2.3,marker='o',ms=4,c=c,label=label)
b.set(xlabel="Level with the phase reversal",ylabel="Trace distance",ylim=(1e-10,1.9),xlim=(0,66))
b.legend(frameon=False,loc="lower left",fontsize=10)
b.grid(axis="y",alpha=.17)
b.set_title("B    The same change on two sources",loc="left",weight="bold",pad=14)
fig.savefig(ROOT/"device.png",dpi=180)
