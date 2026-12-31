"""50B. The amount available for a message independent of the input."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import pi
import numpy as np
from common import ROOT,style,blue,orange
from allcuts import analytic,trivial
style(plt)
fig,a=plt.subplots(figsize=(8.8,4.1),layout="constrained")
q=np.arange(0,180.01,.25)
p=np.array([trivial(analytic([0.,0.,x*pi/180])) for x in q])
a.plot(q,p*100,c=blue,lw=2.4,label="Largest input-independent part")
a.axhline(100/16,c=orange,ls="--",label="Needed to save one qubit in sixteen")
a.scatter([90],[100*p[360]],color=blue)
a.set(xlabel="Third dial relative to the other two (degrees)",ylabel="Share of launches (%)",xticks=range(0,181,30),ylim=(0,39))
a.set_title("Ignoring the input fails near a perpendicular third dial",weight="bold",fontsize=12)
a.legend(frameon=False,loc="upper center",fontsize=9)
fig.savefig(ROOT/"allcuts.png",dpi=180)
