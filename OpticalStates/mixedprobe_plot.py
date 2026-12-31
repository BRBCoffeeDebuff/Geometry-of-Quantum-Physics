"""43D. The product profile and the weak-probe limit."""
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.25), layout="constrained")
rows = read("mixedprobe-data")
styles = [("plateau", "Cosine × constant", blue), ("cos", "Two cosines", green),
          ("held", "Mixed harmonics", orange), ("constant", "Reciprocal profiles", gray)]
for name, label, color in styles:
    r = [v for v in rows if v["profile"] == name and float(v["strength"]) >= .001]
    xx = [float(v["strength"]) for v in r]
    ax.plot(xx, [float(v["ratio"]) for v in r], "o-", label=label, color=color, markersize=4)
    ax.axhline(float(r[0]["limit"]), c=color, ls=":", alpha=.75)
ax.set(xscale="log", title="One shape for each product", xlabel="Common drive strength s",
       ylabel="Excitation probability divided by s⁴", ylim=(-.025, .35))
ax.legend(frameon=False, fontsize=9, loc="center left", bbox_to_anchor=(0, .625))
r = [v for v in rows if v["profile"]=="plateau" and float(v["strength"]) <= .125]
xx = [float(v["strength"]) for v in r]
bx.axhline(.125, ls=":", color=gray, label="Analytic limit")
for col, lab, c, mk in (("ordinary", "Direct subtraction", orange, "o"), ("ratio", "Stable determinant", blue, "+")):
    bx.plot(xx, [float(v[col]) for v in r], mk+"-", color=c, label=lab, lw=1.6, ms=7, mfc="white")
bx.set(xscale="log", xlabel="Common drive strength s", title="A false zero at very small strength",
       ylim=(-.014,.153))
bx.legend(frameon=False, fontsize=10, loc="lower right")
fig.savefig(ROOT/"mixedprobe.png", dpi=180)
