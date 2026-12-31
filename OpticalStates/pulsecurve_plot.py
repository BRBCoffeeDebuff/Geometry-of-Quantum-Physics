"""43J. Curvature of prepared rays and finite angles."""
import numpy as np
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.3,4.2),layout="constrained")
r = [row for row in read("pulsecurve-data") if row["case"]=="spin"]
labs = ["Cosine","Double rate","With offset","Mixed pulse"]
a.barh(labs,[float(v["curvature"]) for v in r], color=[blue,green,blue,gray],height=.56)
a.scatter([float(v["predicted"]) for v in r],labs,color=orange,marker="|",s=200,label="From repetition")
a.set(xlabel="Intrinsic curvature at the blank", title="One spin pair, four pulse shapes",
      xlim=(0,3.22))
a.invert_yaxis()
a.legend(frameon=False,loc="center",bbox_to_anchor=(.71,.63),fontsize=9,facecolor="white",framealpha=1.)
for k, col, lab in (("first",blue,"Cosine"),("second",green,"Double rate")):
    rows = [r for r in read("pulsecurve-finite") if r["case"]=="spin" and r["shape"]==k]
    x = [float(r["radius"]) for r in rows]
    b.plot(x,[float(r["blank"]) for r in rows], c=col,lw=2.2,label=lab)
b.plot(x,[float(r["free"]) for r in rows], color=gray,ls="--",label="Independent waves")
b.set(title="Overlap after a quarter-turn", xlabel="Calibrated pulse radius",ylabel="Probability of the reference pattern",
      ylim=(-.02,1.04))
b.legend(frameon=False, fontsize=10)
fig.savefig(ROOT/"pulsecurve.png",dpi=180)
