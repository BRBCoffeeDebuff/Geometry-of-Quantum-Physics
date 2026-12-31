"""Compare fixed-input readouts and the retuned witness from 26E."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent


def table(name):
    return np.genfromtxt(root/f"{name}.csv",names=True,delimiter=",")


data = table("fixed-efficiency")
fixed = data[data["power"] == 3]
allm = table("local-data")
retune = allm[(allm["alpha"]==.5) & (allm["decades"]<=12)]
assert np.array_equal(fixed["decades"],retune["decades"])
ink, blue, orange, green = "#172f46","#445ba0","#b04a21","#037665"
plt.rcParams.update({"font.size":11, "axes.spines.top":False,
                     "axes.spines.right":False, "text.color":ink,
                     "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
fig,(ax,bx) = plt.subplots(1,2,figsize=(12.7,5.8),gridspec_kw={"width_ratios":[1,1.1]})
fig.subplots_adjust(top=.73,bottom=.21,left=.14,right=.97,wspace=.38)
fig.text(.045,.91,"What does the detector need to change?",size=21,weight="bold")
fig.text(.045,.84,"The same photon preparation and window across readouts    /    Predictions under ideal quantum measurements",size=12)
ax.set_title("One false alarm in 10,000 trials",size=12,weight="bold",pad=14,loc="left")
z = fixed[fixed["decades"]==4][0]
readings = np.array([z["quadrature"],z["reverse"],z["count"],z["hit"]])*1e4
ax.barh(range(4),readings,color=["#8393a1",orange,blue,green],height=.54)
ax.set_yticks(range(4),["One quadrature","Phase flipped","Number only","Full readout"])
ax.set_xlim(0,22)
ax.set_xlabel("Hits per 10,000 photon trials")
for i,y in enumerate(readings):
    ax.text(y+.42,i,f"{y:.2f}",va="center",weight="bold")
ax.set_axisbelow(True)
ax.grid(axis="x",alpha=.2)
bx.set_title("How much does retuning the input help?",loc="left",size=12,weight="bold",pad=14)
x = fixed["decades"]
ratios = retune["witness"]/fixed["hit"]
bx.semilogy(x,ratios,"o-",color=green,lw=2.8)
for j in (0,2,5,7):
    bx.text(x[j]+(.12 if j==0 else -.13),ratios[j]*(2.7 if j==0 else 1.45), f"{ratios[j]:,.1f}×",
            ha="right" if j>0 else "left",color=green,weight="bold")
bx.set_ylim(1,1.6e6)
bx.grid(axis="y",alpha=.25)
bx.set_xticks([2,4,6,8,10,12],[f"$10^{{{i}}}$" for i in [2,4,6,8,10,12]])
bx.set_xlabel("Vacuum trials per false alarm")
bx.set_ylabel("Retuned hits / best fixed-pair hits")
fig.text(.045,.058,"Left   /   One fixed pair of pulse shapes. The phase flip keeps the original decision rule.",size=10.6)
fig.text(.045,.019,"Right   /   The retuned counter collects a different shape at every point. Connecting lines guide the eye.",size=10.6)
fig.savefig(root/"fixed.png",dpi=170)
