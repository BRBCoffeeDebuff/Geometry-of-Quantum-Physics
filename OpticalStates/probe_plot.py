"""Signal testing with a fixed mean budget. All points are calculations."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.7,4.85))
fig.subplots_adjust(left=.085,right=.968,top=.755,bottom=.195,wspace=.31)
fig.suptitle("The price of testing rare, bright pulses",x=.038,y=.96,ha="left",weight="bold",fontsize=17)
rr = read("probe-flags")[:24]
for k,c,name in [('power',blue,'Power law'),('thermal',orange,'Thermal')]:
    y = [float(r[k]) for r in rr]
    a.semilogy([int(r['n']) for r in rr],y,c=c,lw=2.4,label=name)
    a.scatter(8,y[7],s=48,c=c)
a.axvline(8,color=gray,ls=':',lw=1,zorder=0)
a.text(8.6,3e-10,"Level 8",color=gray)
a.legend(frameon=False,loc="lower left",fontsize=10)
a.set(xlabel="Level that alone triggers a flag",ylabel="Probability per launch",xlim=(1,24))
a.set_title("A    Give each source a budget of ½",loc="left",weight="bold",pad=13)
r = read("probe-data")
for d,t,c,name in [(1,.4,blue,"One mode, 0.4"),(1,.5,orange,"One mode, 0.5"),(2,.4,green,"Two modes, 0.4")]:
    u = [v for v in r if int(v['modes'])==d and float(v['budget'])==.5 and float(v['theta'])==t]
    b.plot([int(v["max_level"]) for v in u],[float(v["lp"]) for v in u],color=c,marker='o',lw=2,label=name)
b.axhline(1.452295268217,color=blue,ls=':',lw=1.5)
b.set(xlabel="Largest allowed occupation",ylabel="Best constant  (smaller is better)",xlim=(0,67))
b.legend(frameon=False,loc="upper left",fontsize=9)
b.set_title("B    Raise the cutoff in the calculation",loc="left",weight="bold",pad=13)
fig.savefig(ROOT/"probe.png",dpi=180)
