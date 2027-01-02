"""Read the measured scores and compare the common bound."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,ROOT

style(plt)
a=read("insideclock-data")
x=np.array([float(r["L"]) for r in a])
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,3.65),layout="constrained")
for key,label,color in [("switched","Switch first",blue),("common","One earlier reading",orange)]:
    ax.plot(x,[100*float(r[key]) for r in a],color=color,label=label,lw=2)
ax.axhline(50-25*np.sqrt(2),ls=":",c=gray,label="Ideal earlier reading")
ax.set(xlabel="Mean total order allowed",ylabel="Mistakes (%)",title="A clock in two arms",xlim=(0,2.5),ylim=(5,52))
ax.legend(frameon=False,fontsize=9)
ctl=read("insideclock-controls")
keys=["Joint wave","Measure orders","Match marginals","Product","Twirl product"]
bx.barh(keys,[100*float(r["switched"]) for r in ctl[:5]],color=[blue,gray,gray,orange,orange],height=.62)
bx.invert_yaxis()
bx.set(title="Same local order probabilities",xlabel="Mistakes with switch first (%)",xlim=(0,52))
fig.savefig(ROOT/"insideclock.png",dpi=180)
