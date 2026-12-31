"""50Q. A small mark probability difference requires clean records."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray
from scipy.stats import binom
style(plt)
r=read("crossingtrial-data")[0]
p=read("crossingtrial-power")
fig,(a,b)=plt.subplots(1,2,figsize=(9.7,4.25),layout="constrained")
x=np.arange(182250,186220,4)
for key,label,c in [("floor","Corrected null floor",orange),("alternative","Planar example",blue)]:
    a.plot(x/1000,binom.pmf(x,int(r["launches"]),float(r[key])),c=c,label=label,lw=2)
a.axvline(int(r["critical"])/1000,ymax=.84,c=gray,ls=":")
a.set(xlabel="Marked trials (thousands)",ylabel="Probability per count",ylim=(0,.00156))
a.legend(loc="upper center",frameon=False,fontsize=9)
a.set_title("Reject at 184,247 or fewer",weight="bold",fontsize=12)
b.plot([100*float(v["miss"]) for v in p],[float(v["power"]) for v in p],c=blue,lw=2)
b.axhline(.9,c=gray,ls=":")
b.scatter([100*float(r["maxmiss"])],[.9],color=orange,zorder=4)
b.set(xlim=(0,.65),ylim=(0,1.04),xlabel="Independent missing records (%)",ylabel="Rejection probability")
b.set_title("Power at 500,000 launches",weight="bold",fontsize=12)
fig.savefig(ROOT/"crossingtrial.png",dpi=180)
