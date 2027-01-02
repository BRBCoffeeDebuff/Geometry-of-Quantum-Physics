import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,green,blue,orange,gray
import numpy as np
style(plt)
q=read("smallturns-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.3),layout="constrained")
t=[r for r in q if r["case"]=="drift"]
for lab,c,name in [("wrong",green,"Direct full-angle test"),("limit",blue,"Small-angle guarantee")]:
    a.plot([float(d["parameter"]) for d in t],[min(1.,float(d[lab])) for d in t],color=c,label=name,lw=2)
a.set(xlabel="Actual rotation rate in place of one",ylabel="Chance of other than one mark",title="A check using shorter turns")
a.legend(frameon=False,fontsize=9)
s=np.linspace(0,1,450)
for k,c in [(1,green),(7,orange)]:
    b.plot(s,(5+4*np.cos(k*np.pi*s))/9,color=c,lw=2,label="Rate "+str(k))
s=np.arange(4)/3
b.scatter(s,(5+4*np.cos(np.pi*s))/9,color=blue,zorder=5,label="Same sampled return")
b.set(xlabel="Fraction of a half-turn on one arm",ylabel="Return to the prepared wave",title="Agreement between samples can fail")
b.legend(frameon=False,fontsize=8,loc="upper center",bbox_to_anchor=(.5,-.15),ncol=3)
fig.savefig(ROOT/"smallturns.png",dpi=180)
