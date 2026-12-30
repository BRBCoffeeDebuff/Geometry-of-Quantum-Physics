"""43B. Plot saved integrated mean powers."""
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.3, 4.4), layout="constrained")
weak = read("meanpower-weak")
ax.plot([0,1], [1,0], color=blue, lw=2, label="Predicted fraction")
ax.scatter([float(r["u"]) for r in weak], [float(r["fraction"]) for r in weak],
           edgecolor=green, facecolor="white", s=43, linewidth=1.8, zorder=3, label="Time integral")
ax.set(xlabel="Probability of the one-particle component", ylabel="Mean-wave energy / total energy",
       title="A superposition approaches the limit", xlim=(-.035,1.04), ylim=(-.04,1.05))
ax.legend(frameon=False)
data = {r["case"]: r for r in read("meanpower-data") if r["grid"]=="32"}
data["alias"] = read("meanpower-break")[1]
keys = ["random-sign", "missing-high", "slack", "held", "gain-error", "alias"]
labels = ["Random sign","Missing band","Slack","Coherent","Gain error","Aliasing"]
vals = [float(data[k]["fraction"]) for k in keys]
bx.barh(labels, vals, color=[gray, gray, blue, green, orange, orange], height=.62)
bx.axvline(1, ls=":", lw=1.3, c=gray)
for j, v in enumerate(vals):
    bx.text(v+.035, j, f"{v:.2f}", va="center", color=gray)
bx.set(xlim=(0,1.71), xlabel="Mean-wave energy / total energy", title="Two ways to fake an excess")
fig.savefig(ROOT/"meanpower.png", dpi=180)
