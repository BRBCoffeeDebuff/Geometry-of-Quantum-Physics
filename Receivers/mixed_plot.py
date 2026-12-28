"""Two angular windows for a fixed real contrast radius."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, blue, green, gray, orange, ink

style(plt)
fig = plt.figure(figsize=(10.6, 5))
gs = fig.add_gridspec(1, 2, left=.055, right=.968, bottom=.17, top=.76,
                      width_ratios=[1, 1.26], wspace=.27)
ax = fig.add_subplot(gs[0, 0])
x = np.linspace(-np.pi, np.pi, 2001)
for j, arm, color in ((1., 2, blue), (.70, 3, orange)):
    angle = np.pi*next(float(d["error_arc"]) for d in read("mixed-arcs")
                       if float(d["radius"]) == 3 and int(d["arm"]) == arm)
    ax.plot(j*np.cos(x), j*np.sin(x), color="#d5dfe3", lw=8)
    a = np.linspace(-angle, angle, 201)
    ax.plot(j*np.cos(a), j*np.sin(a), color=color, lw=8, solid_capstyle="butt")
    ax.plot([0, j*np.cos(angle)], [0, j*np.sin(angle)], color=color, lw=1)
    ax.plot([0, j*np.cos(angle)], [0, -j*np.sin(angle)], color=color, lw=1)
    ax.text(-.54, .18 if arm == 2 else -.22, f"{angle*360/np.pi:.0f}°", ha="left", color=color,
            weight="bold", fontsize=12)
ax.set_aspect("equal")
ax.set_xlim(-1.13, 1.13)
ax.axis("off")
ax.text(.5, -.08, "One example at radius 3", transform=ax.transAxes, ha="center", color=gray)
ax.set_title("A full turn of the unused paths", pad=10, fontsize=12, weight="bold")
ax = fig.add_subplot(gs[0, 1])
rows = read("mixed-curve")
r = [float(row["radius"]) for row in rows]
for k, label, color, ls in (("wide", "Two paths forced", blue, "-"),
                            ("narrow", "Three paths possible", orange, "-"),
                            ("ceiling", "34.4% of the blue arc", green, "--")):
    ax.semilogx(r, [float(row[k]) for row in rows], color=color, lw=2.1, ls=ls, label=label)
ax.set(xlabel="Contrast radius in the rotation plane", ylabel="Fraction of the turn", ylim=(-.015, .54),
       xlim=(1, 100), xticks=[1, 2, 4, 10, 30, 100], xticklabels=["1", "2", "4", "10", "30", "100"])
ax.legend(frameon=False, fontsize=9.8, loc="center right", bbox_to_anchor=(1, .552))
ax.set_title("The narrower arc has a ceiling", pad=10, fontsize=12, weight="bold")
fig.text(.035, .928, "A mixed wave can pass 65 tests and fail a rotation", fontsize=18, weight="bold")
fig.text(.035, .85, "Blue marks a forced win with two paths. Orange allows any possible win after the third path is mixed in.",
         fontsize=10.6, color=gray)
fig.savefig(ROOT/"mixed.png", dpi=180)
