import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green
style(plt)
D = [r for r in read("pathforecast-data") if r["lam"]=="1"]
n = [int(r["bins"]) for r in D]
fig, ax = plt.subplots(figsize=(7.45,4.55),layout="constrained")
upper = [float(r["minimum"]) for r in D]
trial = [float(r["list_signed"]) for r in D]
ax.fill_between(n, upper, 1, color=green, alpha=.10)
ax.plot(n,upper,marker="o",ms=4,lw=2,color=blue,label="Minimum from the observed fringe")
ax.plot(n,trial,marker="o",ms=4,lw=2,color=orange,label="Controller sharing the list of signs")
ax.text(280,.73,"Compatible with the bound",ha="center",color=green)
ax.set(xscale="log",xlabel="Time bins",ylabel="Signed score relative to ideal writing",
       title="Can information about the path alone explain the prediction?",ylim=(0,1.02))
ax.set_xticks([4,16,64,256,1024,4096,8192],["4","16","64","256","1,024","4,096","8,192"])
ax.grid(alpha=.13)
ax.legend(frameon=False,fontsize=9,loc="upper right")
fig.savefig(ROOT/"pathforecast.png",dpi=155)
