"""31P. Absolute probabilities including the unread loss bath."""
from common import ROOT, read, style, gray, blue, orange
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,axes = plt.subplots(1,2,figsize=(11.6,5.75),sharey=True)
fig.subplots_adjust(left=.086,right=.965,top=.71,bottom=.24,wspace=.105)
fig.text(.047,.914,"One flash hides a phase that two flashes reveal",weight="bold",size=16)
fig.text(.047,.837,"Both devices pass 80% at every frequency. The two internal delays have the same length in both devices.",color=gray)
rows = read("echo-data")
x = np.arange(5)
for ax,mode,title in zip(axes,("single","in_phase"),("Single flash","Two adjacent, in-phase flashes")):
    for i,(label,c) in enumerate([("No phase reversal",blue),("Both phases reversed",orange)]):
        r = [t for t in rows if t["pulse"]==mode][i]
        q = [100*float(r[k]) for k in ("ns5","ns6","ns7","ns8","miss")]
        ax.bar(x+(i-.5)*.36,q,width=.34,color=c,label=label)
    ax.axvline(3.5,ls=":",lw=1,color=gray)
    ax.set_title(title,loc="left",size=12,weight="bold",pad=13)
    ax.set(xticks=x,xticklabels=["5","6","7","8","Miss"],ylim=(0,55),xlabel="Arrival time after launch (ns)")
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.16)
axes[0].set_ylabel("Share of all launches (%)")
axes[1].legend(frameon=False,fontsize=9.4,loc="upper right")
fig.text(.047,.08,"The earliest occupied slot stays at 5 ns. Reversing the phases moves 40% of all launches from the 6 ns slot to the 7 ns slot.",color=gray,size=10)
fig.text(.047,.035,"Bars show ideal single-photon probabilities. Normalized classical pulse energies have the same values.",color=gray,size=10)
fig.savefig(ROOT/"echo.png",dpi=180)
