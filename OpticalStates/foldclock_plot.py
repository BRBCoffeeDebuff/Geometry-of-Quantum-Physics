"""51Q. Finite observation windows and frequency resolution."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.2),layout="constrained")
rows=read("foldclock-curve")
v=lambda k:[float(r[k]) for r in rows]
for ax,k,lab,col in [(a,"on_grid","Matched frequency",blue),(a,"drift","0.3% below target",orange),
                     (b,"continuous","Windowed cost",green),(b,"continuous_limit","Long-time limit",gray)]:
    ax.semilogx(v("K"),v(k),label=lab,color=col,lw=2)
a.set(title="A small mismatch accumulates",xlabel="Hidden cycles",ylabel="Coherence of the target harmonic",ylim=(-.04,1.18))
b.set(title="A continuous spectrum of mean 0.5",xlabel="Hidden cycles",ylabel="Mean integer order of the simulation")
for ax in [a,b]:
    ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"foldclock.png",dpi=180)
