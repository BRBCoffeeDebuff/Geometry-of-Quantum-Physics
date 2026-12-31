"""43C. Plot the unconditional return as angle and gain vary."""
import numpy as np
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.2, 4.3), layout="constrained")
for a in (ax, bx):
    a.axhline(1, color=green, lw=2, label="Independent fields")
    a.set_xlim(0, 2)
rows = read("twodrives-angle")
ax.plot([float(r["angle"])/np.pi for r in rows], [float(r["blank"]) for r in rows],
        color=blue, lw=2.3, label="Spin currents")
ax.scatter([1], [np.exp(-.5)], c=blue)
ax.text(1, .627, "0.607", ha="center")
ax.set(ylim=(.55,1.05), xlabel="Second drive angle in units of π",
       ylabel="Probability of the blank state", title="After four operations")
ax.legend(frameon=False, loc="center")
rows = read("twodrives-strength")
v = np.array([float(r["amp"]) for r in rows])
bx.plot(v, np.exp(-.5*v**2), c=blue, lw=2.3, label="One filled edge")
bx.plot(v, [float(r["two_edges"]) for r in rows], color=orange, ls="--", lw=2, label="Extra lower edge")
bx.scatter(v[::4], [float(r["blank"]) for r in rows[::4]], facecolor="white", edgecolor=blue, zorder=3)
bx.set(ylim=(-.04,1.10), xlabel="First drive peak angle in radians", title="Fixed second drive of π")
bx.legend(frameon=False, loc="lower left", fontsize=10)
fig.savefig(ROOT/"twodrives.png", dpi=180)
