"""Concentration predicted under the same two budget ceilings."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
a=read("weighclock-data")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.3,3.65),layout="constrained")
for w,c in [(1,blue),(.5,orange),(.1,green),(.037,gray)]:
    r=[s for s in a if float(s["width"])==w]
    ax.plot([100*float(s["outside"]) for s in r],[100*float(s["error"]) for s in r],
            label=f"Width {w}",color=c,lw=2)
ax.legend(frameon=False,fontsize=9)
ax.set(xlabel="Launches outside the band (%)",ylabel="Least possible error (%)",title="What a good score rules out",xlim=(0,100))
s=read("weighclock-offsets")
bx.semilogx([float(r['offset']) for r in s],[100*float(r["error"]) for r in s],"o-",color=orange)
bx.axhline(100*(.5-6**.5/6),ls=":",color=gray,label="Ideal fixed total")
bx.set(xlabel="Offset of upper total above two",ylabel="Error (%)",title="No launch has total exactly two")
bx.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"weighclock.png",dpi=180)
