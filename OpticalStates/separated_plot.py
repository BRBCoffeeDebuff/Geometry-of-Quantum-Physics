"""43E. Separated windows and a correlation invisible to linear readout."""
import numpy as np
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.3), layout="constrained")
for t0, c, name in [(0, blue, "First axis"), (1.65, green, "Second axis")]:
    t = np.linspace(-.65, .65, 301)
    val = .5+.5*np.cos(t*np.pi/.65)
    a.plot(t+t0, val, color=c, lw=2.4)
    a.fill_between(t+t0, 0, val, color=c, alpha=.15)
    a.text(t0, 1.05, name, ha="center", color=c)
a.set(xlabel="Angle on the ring in radians", ylabel="Weight on the signed reading",
      title="Record two disjoint intervals", ylim=(0, 1.2))
a.text(.83, .58, "Zero linear\ncorrelation", ha="center", color=gray)
r = read("separated-distance")
xx = [float(v["sep"]) for v in r]
b.plot(xx, [float(v["predicted"]) for v in r], lw=2, c=blue, label="Current kernel")
b.scatter(xx[::3], [float(v["connected"]) for v in r[::3]], edgecolor=green, facecolor="white",
          label="Filled levels", zorder=3)
b.axhline(0, c=gray, ls="--", label="Independent fields")
b.scatter([1.65], [float(read("separated-data")[0]["connected"])], c=orange, zorder=4)
b.text(1.74, .0086, ".00827", color=orange)
b.set(title="The squared readings are correlated", xlabel="Separation of centers in radians",
      ylabel="Excess in the normalized fourth moment", ylim=(-.001,.023))
b.legend(frameon=False)
fig.savefig(ROOT/"separated.png", dpi=180)
