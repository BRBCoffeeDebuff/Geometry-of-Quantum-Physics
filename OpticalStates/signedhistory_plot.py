import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green
style(plt)
D=[r for r in read("signedhistory-data") if r["lam"]=="1"]
n=[int(r["bins"]) for r in D]
fig, ax=plt.subplots(figsize=(7.35,4.45),layout="constrained")
b=[float(r["reference"]) for r in D]
g=[float(r["preloaded"]) for r in D]
ax.fill_between(n, g, b, color=green, alpha=.1)
ax.plot(n,b,color=blue,lw=2,marker="o",ms=4,label="Write the current estimate")
ax.plot(n,g,color=orange,lw=2,marker="o",ms=4,label="Use a shared list")
ax.set(xscale="log",xlabel="Time bins",ylabel="Mean signed score",
       title="Same report sequence law, different recorded histories",ylim=(0,None))
ax.set_xticks([4, 16, 64, 256, 1024, 4096, 8192],["4","16","64","256","1,024","4,096","8,192"])
ax.text(600,.145,"Predictive gain\nfrom hidden hints",ha="center",color=green)
ax.grid(alpha=.15)
ax.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"signedhistory.png",dpi=155)
