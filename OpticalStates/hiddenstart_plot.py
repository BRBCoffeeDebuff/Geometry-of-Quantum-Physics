import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("hiddenstart-data") if r["inner"]=="512" and r["kind"]=="projected"]
v=lambda k:np.array([float(r[k]) for r in D])
fig,(a,b)=plt.subplots(1,2,figsize=(9.6,3.8),layout="constrained")
a.loglog(v("n"),v("TV"),"o-",ms=4,color=blue,label="Timing with arm labels")
a.loglog(v("n"),v("histogram"),"o-",ms=4,color=orange,label="Wait alone vs exponential")
a.loglog(v("n"),v("miss"),"o-",ms=4,color=green,label="Interruption miss")
a.set_ylabel("Difference per launch")
a.legend(fontsize=8,loc="lower left",frameon=False)
a.set_ylim(1.e-8,.35)
b.loglog(v("n"),v("energy_mean"),"o-",ms=4,color=orange,label="Silent energy, time average")
b.loglog(v("n"),np.pi*v("n")*(1-np.exp(-1)),"--",color=blue,label="Large-frequency prediction")
b.legend(fontsize=8,frameon=False)
b.set_ylabel("Energy in units of ℏ per time unit")
for ax in (a,b):
    ax.set_xlabel("Internal beat cycles")
    ax.grid(alpha=.15)
fig.suptitle("Ordinary waiting times can conceal an increasingly energetic meter",fontsize=13)
fig.savefig(ROOT/"hiddenstart.png",dpi=155)
