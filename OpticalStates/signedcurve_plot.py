"""43N. Comparing distances with a fixed sign readout."""
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
rows = read("signedcurve-pulse")
def get(k):
    return [float(r[k]) for r in rows]
r = get("radius")
fig,(a,b) = plt.subplots(1,2,figsize=(10,4))
for ax,name,k in [(a,"Return after a perpendicular pulse","survival"),
                  (b,"Excitation in the +2 arm","plus2")]:
    ax.set_title(name,loc="left",weight="bold",color=ink,pad=12)
    ax.plot(r,get(k+"A"),color=blue,lw=2.8,label="Model A")
    ax.plot(r,get(k+"B"),color=orange,ls="--",lw=2.2,label="Model B")
    ax.set_xlabel("Pulse strength")
    ax.set_ylabel("Probability")
    ax.set_xlim(0,2)
    ax.grid(axis="y",alpha=.16)
    ax.axvline(1.,color=gray,ls=":",lw=1)
a.legend(frameon=False)
b.annotate("4.60% or zero",xy=(1,get("plus2A")[40]),xytext=(.15,.062),
           arrowprops={"arrowstyle":"->","color":gray})
b.set_ylim(-.003,.079)
fig.tight_layout(w_pad=2.6)
fig.savefig(ROOT/"signedcurve.png",dpi=180)
