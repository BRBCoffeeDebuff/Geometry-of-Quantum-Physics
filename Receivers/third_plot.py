"""Show the logic for one troublesome wave and the failure of a wider rotation."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, blue, orange, gray, green, ink

style(plt)
fig = plt.figure(figsize=(10.8, 5))
gs = fig.add_gridspec(1, 2, left=.08, right=.968, bottom=.18, top=.735, wspace=.34)
ax = fig.add_subplot(gs[0, 0])
data = read("third-data")
j = max(range(1, 65), key=lambda i: float(data[i]["edge_lead"]))
for k, (label, case, row) in enumerate([("Photon\ntest", "ideal_", 0), ("Wave\ntest", "edge_", 0),
                                      ("Wave\nprobe", "edge_", j), ("Photon\nprobe", "ideal_", j)]):
    v = [float(data[row][case+str(i)]) for i in (1, 2, 3)]
    for i, share in enumerate(v):
        ax.bar(k+.235*(i-1), share, width=.202, color=(orange, blue, "#9bafbc")[i])
    ax.text(k-.235, v[0]+.037, f"{v[0]:.3f}", color=orange, fontsize=10, ha="center")
    ax.set_xticks(list(range(k+1)), ["Photon\ntest", "Wave\ntest", "Wave\nprobe", "Photon\nprobe"][:k+1])
ax.set(ylim=(0, 1.06), ylabel="Photon probability or wave energy share")
ax.set_title("One wave that barely wins the test", loc="left", pad=12, fontsize=12, weight="bold")
ax = fig.add_subplot(gs[0, 1])
v = sorted((float(r["h"]), float(r["best_probe_lead"])) for r in read("third-edge"))
ax.axhline(0, color=ink, lw=1)
for h, y in v:
    color = green if y > 0 else orange
    ax.vlines(h, 0, y, color=color, lw=1.8)
    ax.scatter(h, y, color=color, s=44, zorder=3)
ax.set(xlim=(.04, .21), ylim=(-.114, .126), xticks=[h for h, y in v],
       xlabel="Test amplitude h", ylabel="Best probe lead over the next port")
ax.text(.128, .082, "Forced win", color=green, weight="bold")
ax.text(.046, -.071, "No probe wins", color=orange, weight="bold")
ax.set_title("A larger rotation can break the test", loc="left", pad=12, fontsize=12, weight="bold")
fig.text(.036, .92, "The brightest port can be a quantum dark port", fontsize=18, weight="bold")
fig.text(.036, .844, "Left    Orange marks the designated port.       Right    A different near-tie wave for each test amplitude.",
         color=gray, fontsize=11)
fig.savefig(ROOT/"third.png", dpi=180)
