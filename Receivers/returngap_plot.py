"""Calibration gap and the test strength as the template changes."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, blue, orange, green, gray, ink
from returngap import P, critical, target, optics

style(plt)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.7, 5))
fig.subplots_adjust(left=.078, right=.968, top=.738, bottom=.19, wspace=.31)
c = target(2, P)
w = critical(2, P)
for i, z in enumerate((c, w)):
    x = np.arange(3)+i*.32-.16
    bars = ax.bar(x, z**2, width=.29, color=(blue, green)[i],
                  label=("Reference", "Closest blue win")[i])
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=10)
ax.set(xticks=[0, 1, 2], xticklabels=["Blue 1", "Blue 2", "Orange"],
       ylim=(0, .92), ylabel="Energy share before the choice")
ax.legend(frameon=False, loc="upper left", fontsize=10)
ax.set_title("The smallest change creates a tie", loc="left", fontsize=11.6, weight="bold", pad=10)
rows = read("returngap-curve")
for n, color in ((1, gray), (2, green), (3, orange), (8, blue)):
    z = [r for r in rows if int(r["n"]) == n]
    bx.plot([float(t["p"]) for t in z], [100*float(t["product"]) for t in z],
            color=color, lw=2.25, label=str(n))
bx.scatter([P], [100*P*(abs(optics(c) @ w)**2)[1:].sum()], s=49, color=green, zorder=5)
bx.set(xlim=(0, 1), ylim=(-.1, 7), xlabel="Photon probability on the blue side",
       ylabel="Minimum average missed energy (%)")
bx.set_title("Choose a more revealing split", loc="left", fontsize=11.6, weight="bold", pad=10)
bx.legend(frameon=False, title="Blue pads", loc="upper right", fontsize=9.4, title_fontsize=10)
fig.text(.031, .92, "Changing the brightest pad costs a perfect return", weight="bold", fontsize=17)
fig.text(.031, .834, "A single blue win leaves at least 15.85% outside the return. Matching the 21.13% blue rate costs 3.35% on average.",
         fontsize=10.4, color=gray)
fig.savefig(ROOT/"returngap.png", dpi=180)
