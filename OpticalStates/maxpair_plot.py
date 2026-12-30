"""43G. Show the closure boundary and two fourth-moment matches."""
import matplotlib.pyplot as plt
import numpy as np
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig, (a, b) = plt.subplots(1, 2, figsize=(10.3, 4.35), layout="constrained")
rows = read("maxpair-bound")
xx = np.array([float(r["rho"]) for r in rows])
a.fill_between(xx, 0, xx*(1-xx), color="#e1edf1")
a.plot(xx, xx*(1-xx), color=blue, lw=2, label="Universal bound")
a.scatter(xx[::4], [float(r["residual1"]) for r in rows[::4]], facecolor="white",
          edgecolor=green, label="Attaining examples", zorder=3)
a.set(xlabel="Normalized mixed response ρ", ylabel="Squared residual in vacuum units",
      title="At either endpoint the error vanishes", ylim=(-.01, .275))
a.legend(frameon=False, loc="lower center", bbox_to_anchor=(.5,.15))
data = read("maxpair-instrument")[1:3]
for r, offset, c in zip(data, [-.17,.17], [blue, orange]):
    counts = np.array([float(r[k]) for k in ["none", "one", "two", "all_three"]])
    vals = np.cumsum(counts[::-1])[::-1][1:]
    b.bar(np.arange(1,4)+offset, vals, .32, color=c, label="Preparation "+r["case"])
b.set(title="The third attempt separates the models",
      xticks=[1,2,3], xlabel="Number of consecutive successes required", ylabel="Probability of reaching that number",
      ylim=(0,.37))
b.legend(frameon=False)
b.text(3.17,.037,"2/81", color=orange, ha="center")
fig.savefig(ROOT/"maxpair.png", dpi=180)
