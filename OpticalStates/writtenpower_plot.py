import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange

style(plt)
R=read("writtenpower-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.2),layout="constrained")
r=[x for x in R if x["case"]=="sphere" and float(x["second"])==160]
q=[x for x in R if x["case"]=="menu"]
a.semilogx([float(x["size"]) for x in r],[float(x["value"]) for x in r],marker="o",
           color=blue,label="All directions at one power")
a.semilogx([float(x["size"]) for x in q],[float(x["value"]) for x in q],marker="o",
           color=green,label="Lower bound from signed axes")
a.axhline(float(q[0]["third"]),c=orange,ls="--",label="Unlimited directions")
a.set(xlabel="Number of real coordinates",ylabel="Total cost / harmonic cost",title="What does a 0.25-unit pulse need?",ylim=(.9,3.3))
a.legend(frameon=False,loc="lower right")
r=[x for x in R if x["case"]=="unlimited"]
b.semilogx([float(x["size"]) for x in r],[float(x["value"]) for x in r],color=blue,lw=2.2)
b.axhline(1.4,c=green,ls="--",label="High-power limit")
b.set(title="A single extra signal at every power",xlabel="Pulse action in calibrated units",
      ylabel="Total cost / harmonic cost",ylim=(.9,3.7))
b.legend(frameon=False)
fig.savefig(ROOT/"writtenpower.png",dpi=180)
