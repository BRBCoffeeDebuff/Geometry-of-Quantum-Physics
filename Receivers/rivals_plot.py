"""Power-law comparison and boundary control at identical optical settings."""
import matplotlib.pyplot as plt
from common import ROOT, read, style, orange, green, blue, gray, ink

style(plt)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.6, 4.8))
fig.subplots_adjust(left=.092, right=.97, bottom=.17, top=.72, wspace=.38)
ax.barh([1, 0], [1600, 1200], height=.48, color=[blue, green])
ax.set(yticks=[1, 0], yticklabels=["Photon", "Wave\nlimit"], xlim=(0, 1800), ylim=(-.55, 1.55),
       xticks=[0, 400, 800, 1200, 1600], xlabel="Marked wins per million launches")
for j, x in enumerate([1200, 1600]):
    ax.text(x-65, j, f"{x:,}", color="white", fontweight="bold", ha="right", va="center", fontsize=12)
ax.set_title("Match the 1% binary rate first", loc="left", pad=9, weight="bold", fontsize=12)
r = read("rivals-edge")
x = [float(v["h"]) for v in r]
y = [float(v["direct"])*1e6 for v in r]
bx.loglog(x, y, "o-", color=orange, lw=2)
bx.annotate("1.93 per million", xy=(.04, y[1]), xytext=(.013, 110),
            arrowprops={"arrowstyle":"->", "color":gray}, fontsize=10)
bx.set(xlabel="Marked amplitude from A", ylabel="Wins per million launches",
       xticks=x, xticklabels=[".01", ".04", ".08", ".16", ".25"], ylim=(.003, 10000))
bx.set_title("One deficit reaches zero", loc="left", pad=9, weight="bold", fontsize=12)
fig.text(.027, .912, "Two random rivals make it harder for a dim port to win", weight="bold", fontsize=17)
fig.text(.027, .83, "Left    Both transverse deficits are at least .35.      Right    A boundary example wins despite zero binary wins.",
         fontsize=10.4, color=gray)
fig.savefig(ROOT/"rivals.png", dpi=180)
