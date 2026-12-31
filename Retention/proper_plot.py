"""Draw computed alarm curves and the proper time needed to reach them."""
import matplotlib.pyplot as plt
import numpy as np
from common import style, read, blue, orange, green, gray, ROOT

style(plt)
fig, (a, b) = plt.subplots(1, 2, figsize=(11.6, 5.65), gridspec_kw={"width_ratios": [1.25, 1]})
fig.subplots_adjust(top=.734, bottom=.218, left=.074, right=.964, wspace=.31)
scan = read("proper-scan")
for k, name, color in [("phased", "External phase control", blue),
                       ("half_battery_rate", "Half-speed work store", orange),
                       ("closed", "Freely evolving work store", green)]:
    rows = [r for r in scan if r["protocol"] == k]
    y = [float(r["alarm"]) for r in rows]
    a.plot([int(r["tick"])/2 for r in rows], y, lw=2.6, label=name, color=color)
    a.scatter([33.5], [y[67]], s=34, color=color, zorder=5)
a.axvline(33.5, color=gray, ls=":", zorder=0)
a.set(xlim=(0, 50), ylim=(-.045, 1.08), xlabel="Elapsed time difference in optical periods",
      ylabel="Alarm probability")
a.legend(loc="upper left", fontsize=9.25, framealpha=1, edgecolor="none")
a.set_title("One wait, three ways to undo the exchange", size=11.6, weight="bold", loc="left", pad=14)
scales = [r for r in read("proper-scales") if r["cycles"] == "33.5"]
t = [float(r["wait_s"]) for r in scales]
y = np.arange(3)[::-1]
b.hlines(y, 1, t, lw=4, color=blue, alpha=.4)
b.scatter(t, y, color=blue, s=52)
for i, v in zip(y, t):
    b.text(v*1.22, i, f"{v:.3g} s", va="center", color=blue)
b.set(xscale="log", xlim=(1, 2800), yticks=y, yticklabels=["1 m", "10 m", "100 m"],
      ylim=(-.45, 2.45), xlabel="Laboratory waiting time (log scale)", ylabel="Height difference")
b.set_xticks([1, 10, 100, 1000], ["1 s", "10 s", "100 s", "1,000 s"])
b.set_title("How long for 33½ periods on Earth?", size=11.6, weight="bold", loc="left", pad=14)
for ax, axis in ((a,"y"), (b,"x")):
    ax.set_axisbelow(True)
    ax.grid(axis=axis, alpha=.17)
fig.text(.04, .915, "The work supply can cancel the clock signal", fontsize=16.5, weight="bold")
fig.text(.04, .837, "In this model the pad is 1.5% short. At the dotted line the two clocks differ by just 67 femtoseconds.", color=gray)
fig.text(.04, .048, "Calculated for a 500 THz reference. The energy-conserving exchange with an exact inverse gives zero at every wait.", fontsize=10, color=gray)
fig.savefig(ROOT/"proper.png", dpi=180)
