"""43I. Matching infinitesimal curvature and differing finite returns."""
import numpy as np
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.5,4.25),layout="constrained")
tri = read("framecurve-triangles")
angles = read("framecurve-angles")
for key, color, label in [("A",blue,"A · two equal"),("B",orange,"B · three unequal")]:
    r = [x for x in tri if x["case"]==key and x["shear"]!="0"]
    a.loglog([float(x["t"]) for x in r], [abs(float(x["estimated"])-np.pi) for x in r],
             "o-", c=color, label=label, ms=4)
    r = [x for x in angles if x["case"]==key]
    b.plot([float(x["angle"])/np.pi for x in r], [float(x["blank"]) for x in r],
           c=color, label=label, lw=2.2)
a.set(title="Both triangle estimates approach π", xlabel="Step size in sheared coordinates",
      ylabel="Absolute curvature error")
a.legend(frameon=False)
turn = np.sqrt(8)
b.axvline(turn, ls=":", c=gray)
b.scatter([turn,turn],[1.,float(read("framecurve-data")[1]["blank"])], c=[blue,orange],zorder=3)
b.text(turn+.08,.79,".799",color=orange)
b.set(title="The same finite rotation separates them", xlabel="Second rotation in units of π",
      ylabel="Probability of the blank state",ylim=(.545,1.04))
b.legend(frameon=False,loc="lower right")
fig.savefig(ROOT/"framecurve.png",dpi=180)
