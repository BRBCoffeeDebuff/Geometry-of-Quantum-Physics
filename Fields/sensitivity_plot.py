"""Separate the limiting fraction from the absolute hit probability at finite dark rate."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from sensitivity import boundary

root = Path(__file__).resolve().parent
def read(name):
    return np.genfromtxt(root/f"sensitivity-{name}.csv",delimiter=",",names=True,
                         dtype=None,encoding="utf-8")


ink,green,blue,orange = "#172f46","#027665","#405d9d","#b14e23"
plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx)=plt.subplots(1,2,figsize=(13,6))
fig.subplots_adjust(left=.081,right=.97,bottom=.218,top=.73,wspace=.28)
fig.text(.055,.91,"A quiet mode can still respond to a photon",size=21,weight="bold")
fig.text(.055,.842,"Window radius equal to pulse time   /   One oscillator, with a click whenever its number is nonzero",size=12)
ax.set_title("As false alarms become rare",loc="left",size=13,weight="bold",pad=13)
xy = np.array([boundary(.5,z)[:2] for z in np.linspace(-8,6.3,110)])
ax.plot(*np.vstack(([2.,0.],xy)).T,color=green,lw=2.6)
results=read("limits")
z=results[(results["alpha"]==.5) & (results["cap"]<=4)]
ax.scatter(z["cap"],z["best_basis"],facecolor="white",s=39,edgecolor=blue,zorder=4,linewidths=1.9)
for r in z:
    ax.annotate(f'{100*r["efficiency"]:.2f}%',(r["cap"],r["efficiency"]),
                xytext=(4,-20),textcoords="offset points",weight="bold",color=blue)
ax.set_xlim(1.95,5.1)
ax.set_ylim(0,1.06)
ax.set_ylabel("Fraction of ideal sensitivity retained")
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.set_xlabel(r"Frequency budget   $L = 2\pi R\bar\omega_{\max}/\log(1/d)$")
ax.grid(alpha=.2)
ax.text(2.75,.34,"Curve   /   Analytical limit",color=green,weight="bold")
ax.text(2.75,.25,"Circles   /   Independent optimization",color=blue,weight="bold")
bx.set_title("One false alarm per 10,000 vacuum gates",loc="left",size=13,weight="bold",pad=13)
data=read("profiles")
bx.axvspan(3.91,4,color="#e6f2eb")
bx.axvline(4,color=ink,ls="--",lw=1.05)
for ids,color,mark in [("mix",green,"D"),("single",orange,"o")]:
    sub=data[np.char.startswith(data["label"],ids)]
    bx.scatter(sub["cost"],sub["hit"]*100,color=color,s=48,marker=mark)
bx.set_xlim(3.91,5.36)
bx.set_ylim(2.45,5.85)
bx.set_ylabel("Hits per 100 photon trials")
bx.set_xlabel("Combined frequency cost in the same units")
bx.grid(alpha=.2)
bx.annotate("5.32   /   Shaped pulse",(4,5.322),xytext=(4.32,5.33),arrowprops={"arrowstyle":"-","color":green},color=green,weight="bold")
bx.text(4.47,3.85,"Single Gaussian\nprofiles",color=orange,weight="bold")
bx.text(4.02,2.66,"Cap of 4",color=ink,weight="bold")
fig.text(.055,.082,"The left panel compares two rates as both tend to zero. The right panel shows the full photon response for ten finite profiles.",size=10.5)
fig.text(.055,.038,"The combined cost includes both frequency signs and suffices to certify a profile below the cap. These are calculations, with no detector data.",size=10.5)
fig.savefig(root/"sensitivity.png",dpi=165)
