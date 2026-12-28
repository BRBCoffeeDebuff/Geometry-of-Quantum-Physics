"""The two-setting test in the physical pad layout and under leakage."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from common import ROOT, read, style, orange, green, blue, gray, ink

style(plt)
fig = plt.figure(figsize=(10.6, 5))
gs = fig.add_gridspec(1, 2, left=.043, right=.963, bottom=.17, top=.72,
                      width_ratios=[1.12, 1], wspace=.29)
ax = fig.add_subplot(gs[0, 0])
ax.set(xlim=(0, 1.05), ylim=(0, 1))
ax.axis("off")
def path(x, y, width, color):
    ax.plot(x, y, lw=width, color=color, solid_capstyle="butt", solid_joinstyle="round")
path([.03, .21], [.55, .55], 11, gray)
path([.21, .32, .55], [.55, .72, .72], 7, blue)
path([.21, .39, .79], [.55, .17, .17], 4.4, orange)
for y in (.54, .89):
    path([.55, .68, .79], [.72, y, y], 3.6, blue)
    ax.add_patch(Rectangle((.79, y-.07), .23, .14, color=blue))
    ax.text(.905, y, "5 / 16", color="white", ha="center", va="center", weight="bold")
ax.add_patch(Rectangle((.79, .1), .23, .14, color=orange))
ax.text(.905, .17, "6 / 16", color="white", ha="center", va="center", weight="bold")
for x, y in ((.21,.55),(.55,.72)):
    ax.plot(x, y, "o", ms=12, mfc="white", mec=ink, mew=2)
ax.text(.016, .62, "A", color=gray, weight="bold")
ax.text(.39, .8, "5 / 8", color=blue, weight="bold")
ax.text(.1, .32, "Switch ±", fontsize=10)
ax.text(.56, .45, "Split", ha="center", fontsize=10)
ax.text(.52, -.11, "The brightest pad gets the smaller branch.", ha="center", color=gray, fontsize=10.2)
ax.set_title("Photon in A, either switch position", fontsize=12, weight="bold", pad=11)
bx = fig.add_subplot(gs[0, 1])
data = read("divide-light")
x = [float(r["aux"])*100 for r in data]
y = [float(r["worst_both"])*100 for r in data]
edge = float(read("divide-size")[0]["ideal_leak_boundary"])*100
bx.axhline(0, color=gray, lw=1)
bx.plot(x, y, color=green, lw=2.4)
bx.axvline(edge, color=gray, ls=":", lw=1.5)
bx.plot(edge, 0, "o", color=orange, ms=7)
bx.text(edge+.043, -1.25, "0.569%", color=orange, weight="bold")
bx.text(.07, -5.75, "One setting must lose", fontsize=10.4, color=ink)
bx.text(.045, 1.48, "Both can win", fontsize=10.4, color=green)
bx.set(xlim=(0, 1.), ylim=(-6.8, 2.6), xlabel="Coherent auxiliary energy (% of signal)",
       ylabel="Best lead in the worse setting (%)")
bx.set_title("How much stray light matters?", weight="bold", fontsize=12, pad=11)
fig.text(.035, .92, "A large branch can end in two smaller pads", weight="bold", fontsize=18)
fig.text(.035, .835, "One photon reaches a blue pad 62.5% of the time. A wave always paying the brightest final pad cannot exceed 50%",
         color=gray, fontsize=10.4)
fig.text(.035, .793, "with an empty auxiliary input. The curve shows the ideal optical limit when that input carries a coherent field.",
         color=gray, fontsize=10.4)
fig.savefig(ROOT/"divide.png", dpi=180)
