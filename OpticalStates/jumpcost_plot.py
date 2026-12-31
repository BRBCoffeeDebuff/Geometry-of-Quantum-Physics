import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green, gray
style(plt)
D = [r for r in read("jumpcost-data") if r["lam"]=="1"]
fig, ax=plt.subplots(figsize=(7.6,4.4),layout="constrained")
for key, label, col in (("weak_share","Weak probe, share on the edge",orange),
                        ("jump","Sudden choice, either scale",blue),
                        ("weak_angle","Weak probe, angle on the edge",green)):
    ax.plot([int(r["steps"]) for r in D],[float(r[key]) for r in D],label=label,
            marker="o",lw=2.2,color=col,ms=4)
ax.set(xscale="log", xlabel="Probe steps in the same interval",
       ylabel="Mean sum of squared changes",title="Changing the scale reverses which record costs less",
       ylim=(.084,.264))
ax.set_xticks([2, 8, 32, 128, 512, 2048, 4096],["2","8","32","128","512","2,048","4,096"])
ax.grid(alpha=.15)
ax.legend(loc="upper right",fontsize=9,frameon=False)
fig.savefig(ROOT/"jumpcost.png",dpi=155)
