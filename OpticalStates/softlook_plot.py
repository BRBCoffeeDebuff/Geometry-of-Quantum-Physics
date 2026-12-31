import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange
style(plt)
rows = [r for r in read("softlook-data") if r["lam"]=="1" and int(r["bins"])>4]
fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.25), layout="constrained")
for a, name in zip(ax, ("dark", "action")):
    for kind, color, label, off in (("coupled", blue, "Reuse each noisy hint", .98),
                                     ("redraw", orange, "Redraw its noise", 1.02)):
        D = [r for r in rows if r["coupling"] == kind]
        a.errorbar([int(r["bins"])*off for r in D], [float(r[name]) for r in D],
                   [2*float(r[name+"_se"]) for r in D], color=color, marker="o",
                   ms=4, capsize=3, lw=2, label=label)
    a.grid(alpha=.15)
    a.set(xscale="log", xlabel="Number of bins", ylim=(0, None))
    a.set_xticks([32, 64, 128, 256, 512, 1024], ["32","64","128","256","512","1,024"])
ax[0].set(title="Same expected dark fraction", ylabel="Fraction at the dark output")
ax[0].legend(frameon=False, fontsize=9, loc="lower right")
ax[1].set(title="Different recording costs", ylabel="Mean action per squared height")
fig.savefig(ROOT/"softlook.png", dpi=155)
