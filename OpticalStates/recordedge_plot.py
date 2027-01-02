import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=[r for r in read("recordedge-data") if r["lam"]=="1"]
fig,ax=plt.subplots(figsize=(7.5,4.65),layout="constrained")
n=[int(r["bins"]) for r in D]
for k,c,l in [("upper",orange,"A continuous recording"),
              ("leading",gray,"Common leading term"),
              ("lower",blue,"Lower bound for every recording"),
              ("error001",green,"Lower bound with contrast deficit 0.001")]:
    ax.plot(n,[float(r[k]) for r in D],color=c,label=l,marker="o" if k!="leading" else None,
            ls="--" if k=="leading" else "-",lw=2,ms=4)
ax.set(xscale="log",title="Writing a share on the edge of a surface",
       xlabel="Time bins in a fixed interval",ylabel="Mean action per squared height scale",ylim=(-.02,1.06))
ax.set_xticks([2,8,32,128,512,2048,8192],["2","8","32","128","512","2,048","8,192"])
ax.grid(alpha=.15)
ax.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"recordedge.png",dpi=165)
