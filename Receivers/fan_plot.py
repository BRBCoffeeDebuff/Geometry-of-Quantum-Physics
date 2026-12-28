"""Show the two winning regions and the importance of measuring the right residuals."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, blue, green, gray, ink, orange
from fan import P, K, sorter, optics

style(plt)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.6, 5.2))
fig.subplots_adjust(left=.082, right=.96, top=.72, bottom=.205, wspace=.35)
c = np.r_[sorter(P)[0], np.zeros(K-1)]
outputs = abs(optics(P, K) @ c)**2
for x, values, width, color, label in ((0, c**2, .34, blue, "Direct"),
                                       (1, outputs, .34, green, "Return")):
    ax.bar(np.arange(6)+(x-.5)*width, values, color=color, width=width, label=label)
ax.set(xticks=np.arange(6), xticklabels=np.arange(1,7), ylim=(0, 1.04), xlabel="Final pad", ylabel="Photon probability")
ax.legend(frameon=False, loc="upper right", fontsize=10)
ax.text(2.6, .60, "Direct success\nPads 1 or 2", color=blue, fontsize=10)
ax.text(2.6, .366, "Return success\nPads 1 to 4", color=green, fontsize=10)
ax.set_title("One photon, two choices", loc="left", pad=10, fontsize=12, weight="bold")
q = np.linspace(.001, .25, 400)
a, b = np.sqrt(q/2), np.sqrt(1-q)
bx.plot(100*q,(b-a)/(b+2*a), color=green, lw=2.2, label="Optimized exits")
bx.plot(100*q,np.sqrt(2)*(b-a)/(1+b+2*a), color=orange, lw=2.2, label="Sum and difference")
bx.axhline(1/np.sqrt(K), color=ink, linestyle="--", lw=1.25)
for row in read("fan-adversary"):
    if int(row["k"])==K and float(row["p"])==P:
        bx.scatter(100*P, float(row["ratio"]), color=green if int(row["optimized"]) else orange, s=48, zorder=3)
bx.set(xlim=(0,25), ylim=(.24, .99), xlabel="Photon probability on blue side (%)",
       ylabel="Required unmatched amplitude ratio")
bx.text(.7, .267, "Below 0.5 a wave can win both", fontsize=10.1, color=ink)
bx.legend(frameon=False, loc="upper right", fontsize=10)
bx.set_title("Which way to turn the two exits?", loc="left", pad=10, fontsize=12, weight="bold")
fig.text(.032, .918, "Dividing the return exposes light that missed it", fontsize=17, weight="bold")
fig.text(.032, .82, "A fair switch gives the photon 54% success. At the marked 8% setting, the optimized optics cap a wave winner at 50%.",
         fontsize=10.3, color=gray)
fig.savefig(ROOT/"fan.png", dpi=180)
