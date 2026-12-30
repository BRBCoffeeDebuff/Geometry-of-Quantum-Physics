"""43F. One-pole limit and probability of the instrument records."""
import matplotlib.pyplot as plt
import numpy as np
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.45), layout="constrained")
rows = read("repeatline-instrument")
x = [float(r["rho"]) for r in rows]
a.stackplot(x, *[[float(r[key]) for r in rows] for key in ("both","only_first","failed_first")],
            colors=[green, blue, "#dce8eb"])
a.text(.5, .75, "Failed first attempt", ha="center")
a.text(.75, .30, "First only", ha="center", color="white")
a.text(.23, .16, "Both", ha="center", color="white")
a.set(xlim=(0,1), ylim=(0,1), xlabel="Normalized mixed response ρ",
      ylabel="Unconditional probability", title="Two attempts with one crossing")
rows = read("repeatline-cut")
xx = [float(r["cutoff"]) for r in rows]
b.loglog(xx, [float(r["ratio"]) for r in rows], "o-", c=blue, label="One pole, smoothly cut")
b.scatter([.0125], [float(read("repeatline-resolution")[-1]["ratio"])],
          color=orange, label="Deeper level cutoff", zorder=4, marker="x", s=65)
b.axhline(.5, ls="--", color=green)
b.text(.025,.68,"Two crossings, uncut", color=green)
b.set(ylim=(3e-5,1.6), xlabel="Removed half-width on circle in radians",
      ylabel="Repeat norm² / free value", title="At maximum response")
b.legend(frameon=False, loc="lower right", fontsize=9)
fig.savefig(ROOT/"repeatline.png", dpi=180)
