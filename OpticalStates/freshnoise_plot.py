import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green
style(plt)
rows = [r for r in read("freshnoise-data") if r["lam"] == "1"]
fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.05), layout="constrained")
for a, ks in zip(ax, [("reference_contrast","preloaded_contrast"), ("reference_floor",)]):
    for key, lab, col in zip(ks, ("Ideal instrument", "Shared future noise"), (blue, orange)):
        a.plot([int(r["bins"]) for r in rows], [float(r[key]) for r in rows],
               lw=2.1, marker="o", ms=3.5, color=col, label=lab)
    a.set(xscale="log", xlabel="Time bins")
    a.set_xticks([4, 32, 256, 2048, 8192], ["4","32","256","2,048","8,192"])
    a.grid(alpha=.15)
ax[0].set(title="Identical sign statistics", ylabel="Weighted mean phase contrast", ylim=(0,1))
ax[0].legend(frameon=False, fontsize=9)
ax[1].set(title="Assuming fresh noise at each step", ylabel="Action floor at ideal scores")
ax[1].set_ylim(bottom=0)
fig.savefig(ROOT/"freshnoise.png", dpi=155)
