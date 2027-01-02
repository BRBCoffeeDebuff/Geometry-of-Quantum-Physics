"""50T. Distances fixed, two different measurements of one optimal score."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
r=read("areacost-data")
def col(key):
    return np.array([float(v[key]) for v in r])
fig,(a,b)=plt.subplots(1,2,figsize=(9.8,4.2),layout="constrained")
for k,c,n in [("balanced",blue,"Balanced limit"),("displaced",green,"Two displaced detectors"),("single",orange,"Single-mode limit")]:
    a.plot(col("n"),col(k),lw=2,c=c,label=n)
a.set(xlim=(0,.36),ylim=(.48,1.),xlabel="Mean signal photons",ylabel="Probability of the right sign")
a.set_title("Same distances, different ceilings",fontsize=11.7,weight="bold")
a.legend(loc="lower right",frameon=False,fontsize=9)
a.axvline(.1,ymax=.59,ls=":",color=gray)
s=read("areacost-area")
for j,c in enumerate([blue,orange,green,gray]):
    v=s[201*j:201*(j+1)]
    b.plot([float(q["hand"]) for q in v],[100*float(q["loss"]) for q in v],
           lw=2,c=c,label="n = "+v[0]["n"])
b.set(xlim=(0,1),ylim=(-.13,6.9),xlabel="Absolute phase area divided by action",ylabel="Late penalty in percentage points")
b.set_title("Signed area sets the penalty",fontsize=11.7,weight="bold")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"areacost.png",dpi=180)
