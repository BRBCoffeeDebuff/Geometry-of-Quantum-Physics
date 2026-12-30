"""43H. Plot the shell estimates and the zero-frequency remainder."""
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig, (a,b) = plt.subplots(1, 2, figsize=(10.2, 4.25), layout="constrained")
rows = [r for r in read("lowbands-data") if r["w2"].startswith("1.414")]
xx = [float(r["cap"]) for r in rows]
a.plot(xx, [float(r["bound"]) for r in rows], "o-", color=blue, label="Lowering bound")
a.plot(xx, [float(r["norm"]) for r in rows], "s-", color=green, label="Two oscillators")
a.scatter([8], [float(read("lowbands-control")[0]["bound"])], marker="x", s=70, color=orange,
          label="Wrong band edge")
a.set(xlabel="Maximum input energy", ylabel="Quadrature norm", title="A finite number of downward steps")
a.legend(frameon=False, loc="upper left", fontsize=10)
rows = [r for r in read("lowbands-soft") if r["order"]=="0"]
xx = [float(r["eps"]) for r in rows]
b.loglog(xx, [float(r["shell_upper"]) for r in rows], color=blue, label="Upper bound at unit energy")
b.loglog(xx, [float(r["vacuum_norm"]) for r in rows], color=green, label="Vacuum norm")
b.axhline(1, color=orange, ls="--", label="Nonlocal zero mode")
b.set(xlabel="Width of omitted low frequencies", ylabel="Norm or upper estimate",
      title="A constant term would survive")
b.legend(frameon=False, loc="lower right", fontsize=9)
fig.savefig(ROOT/"lowbands.png",dpi=180)
