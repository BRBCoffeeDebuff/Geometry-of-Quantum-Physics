"""Finite one-copy brackets from the saved data, with no fitted functions."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
tab = np.genfromtxt(root/"local-data.csv", delimiter=",", names=True)
ink, green, gold = "#19344c", "#007567", "#b34b20"
plt.rcParams.update({"font.size":11, "axes.spines.top":False,
                     "axes.spines.right":False, "text.color":ink,
                     "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
fig, (ax,bx) = plt.subplots(1,2, figsize=(12.6,5.65), gridspec_kw={"width_ratios":[1.05,1]})
fig.subplots_adjust(top=.72, bottom=.20, left=.075, right=.97, wspace=.34)
fig.text(.056,.912,"How much of one photon can a local detector recognize?",
         fontsize=20, weight="bold")
fig.text(.056,.841,"One traveling wave   /   A binary reading in a centered window   /   Calculations in a free quantum field",
         fontsize=12)
ax.set_title("One false alarm per 10,000 vacuum trials", loc="left", pad=13, weight="bold", size=12)
for k, a in enumerate([.75, .5, .25]):
    z = tab[(tab["alpha"] == a) & (tab["decades"] == 4)][0]
    lo, hi = z["witness"]*100, z["upper"]*100
    ax.plot([lo,hi],[k,k], lw=8, color="#cadbe5", solid_capstyle="round")
    ax.scatter([lo],[k],c=green,s=64,zorder=3)
    ax.scatter([hi],[k],c=gold,s=55,zorder=3,marker="D")
    ax.text(lo,k+.18,f"{lo:.2f}%",ha="center",color=green, weight="bold")
    ax.text(hi,k-.28,f"{hi:.2f}%",ha="center",color=gold, weight="bold")
ax.set_xscale("log")
ax.set_ylim(-.58,2.54)
ax.set_yticks([0,1,2], ["0.414","1","2.414"])
ax.set_ylabel("Window radius / pulse time")
ax.set_xlabel("Probability of a hit on a photon trial")
ax.set_xlim(.15,100)
ax.set_xticks([.2,1,5,20,100], ["0.2%", "1%", "5%","20%","100%"])
ax.grid(axis="x", alpha=.23)
bx.set_title("Window radius equal to pulse time", loc="left", pad=13, weight="bold", size=12)
z = tab[(tab["alpha"] == .5) & (tab["decades"] <= 20)]
x = z["decades"]
bx.axhline(1,ls="--",color=ink,lw=1)
bx.fill_between(x,z["witness_ratio"],z["upper_ratio"],color="#dde9ef")
bx.plot(x,z["upper_ratio"],"D-",c=gold,ms=5)
bx.plot(x,z["witness_ratio"],"o-",c=green,ms=5)
bx.set_ylim(.87,2.65)
bx.set_ylabel("Hit probability / leading prediction")
bx.set_xticks([2,4,6,8,10,12,16,20],[f"$10^{{{i}}}$" for i in [2,4,6,8,10,12,16,20]])
bx.set_xlabel("Vacuum trials per false alarm")
bx.text(7,1.93,"Both bounds approach\n"+r"$\frac{2}{\pi}\sqrt{d}\,\log(1/d)$",fontsize=13)
bx.grid(axis="y", alpha=.2)
fig.text(.07,.044,"●   Counting one shaped mode",color=green,weight="bold")
fig.text(.365,.044,"◆   Upper bound for all local measurements",color=gold,weight="bold")
fig.text(.75,.044,"The gap is unresolved.",color=ink)
fig.savefig(root/"local.png", dpi=170)
