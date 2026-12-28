"""The accessible phase contrast and the loophole of an inaccessible label."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, blue, green, gray, ink, orange

style(plt)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.7, 5))
fig.subplots_adjust(left=.08, right=.964, top=.74, bottom=.17, wspace=.42)
rows = read("deadline-data")
for i in (0, 1):
    r = [v for v in rows if int(v["sign_independent"]) == i]
    x, y = ([float(d[key]) for d in r] for key in ("B", "D_max"))
    if i == 0:
        ax.fill_between(x, 0, y, color="#dbeee7")
    ax.plot(x, y, color=(green, gray)[i], lw=2, ls=("-", "--")[i])
ax.scatter([.625], [np.sqrt(15)/4], color=orange, s=44, zorder=5)
ax.annotate("Ideal photon", xy=(.625, np.sqrt(15)/4), xytext=(.715, 1.04),
            arrowprops={"arrowstyle":"->", "color":orange}, fontsize=10, color=orange)
ax.text(.035, .68, "Allowed with\nadaptive timing", color=green, weight="bold")
ax.annotate("Fixed timing", xy=(.835, .33), xytext=(.36, .17), color=gray,
            arrowprops={"arrowstyle":"->", "color":gray})
ax.set(xlim=(0, 1.03), ylim=(0, 1.14), xlabel="Direct blue rate B", ylabel="Phase response D")
ax.set_title("Timing can depend on the first sign", loc="left", fontsize=11.8, weight="bold", pad=10)
names = ["copy", "partial", "one", "erase", "label"]
test = {r["model"]:float(r["D"]) for r in read("deadline-test")}
for i, name in enumerate(names):
    v = test[name]
    color = (gray, blue, green, green, orange)[i]
    bx.barh(i, v, color=color, height=.54)
    bx.text(v+.014, i, f"{v:.3f}", va="center", color=color, fontsize=10.5)
bx.set(xlim=(0, 1.12), ylim=(-.58, 4.55), yticks=range(5),
       yticklabels=["Full copy", "Partial copy", "No copy", "Copy undone", "Hidden label"],
       xlabel="Change in the sole bright rate")
bx.invert_yaxis()
bx.set_title("Which record survives?", loc="left", fontsize=11.8, weight="bold", pad=10)
fig.text(.036, .92, "A recorded choice can cost the next interference signal", fontsize=17, weight="bold")
fig.text(.036, .838, "Left    Ideal limits for the two timing rules.       Right    Model predictions with 96% detection and dark events.",
         color=gray, fontsize=10.6)
fig.savefig(ROOT/"deadline.png", dpi=180)
