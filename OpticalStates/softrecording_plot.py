import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green
style(plt)
rows = [r for r in read("softrecording-data") if r["lam"] == "1"]
fig, ax = plt.subplots(1, 2, figsize=(10.1, 4.35), layout="constrained")
for k, color, name in (("exact", blue, "Exact"), ("fixed", orange, "Fixed error 0.05"),
                       ("quarter", green, "Error 0.15 / bins⁰·²⁵")):
    data = [r for r in rows if r["case"] == k]
    for a, col in zip(ax, ("lower", "achieved")):
        a.plot([int(r["bins"]) for r in data], [float(r[col]) for r in data],
               color=color, lw=2.1, marker="o", ms=3, label=name)
for a, title in zip(ax, ("Required for any recording", "One causal recorder")):
    a.set(xscale="log", xlabel="Time bins at fixed duration", title=title)
    a.set_xticks([2, 16, 128, 1024, 8192], ["2", "16", "128", "1,024", "8,192"])
    a.grid(alpha=.15)
ax[0].set_ylabel("Mean action per squared height")
ax[0].legend(frameon=False, fontsize=9)
ax[1].text(.97, .035, "A ramp replaces the exact pulse\nwhen the budget allows it.",
           transform=ax[1].transAxes, ha="right", va="bottom", fontsize=9)
ax[1].set_ylim(0, 1.02)
fig.savefig(ROOT/"softrecording.png", dpi=150)
