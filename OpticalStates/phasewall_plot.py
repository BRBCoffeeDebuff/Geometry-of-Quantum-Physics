"""Separate Fourier routing from the six-preparation game."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,ax=plt.subplots(figsize=(7.6,4.2),layout="constrained")
for file,c,label in [("data",blue,"Random interferometers"),("search",orange,"Local searches")]:
    v=read("phasewall-"+file)
    ax.scatter([100*float(r["fourier"]) for r in v],[100*float(r["whole"]) for r in v],
               color=c,s=15 if file=="data" else 32,alpha=.55 if file=="data" else .95,label=label)
ax.axvspan(100*(1-1/54),100,color=orange,alpha=.17,label="Excluded by phase constraint")
ax.plot([0,100],[100*(.5+6**.5/6-3*(4-7**.5)*6**.5/48),100*(.5+6**.5/6)],ls=":",c=gray,label="General upper bound")
ax.scatter([100],[100*(.5+6**.5/6)],marker="D",color=green,s=48,label="Unrestricted joint control")
ax.set(xlim=(-2,104),ylim=(-1,99),xlabel="Correct whole delivery of Fourier probes (%)",
       ylabel="Whole and correct in game (%)",title="One layer of nonlinear phase shifts")
ax.legend(loc="lower right",frameon=False,fontsize=9)
fig.savefig(ROOT/"phasewall.png",dpi=180)
