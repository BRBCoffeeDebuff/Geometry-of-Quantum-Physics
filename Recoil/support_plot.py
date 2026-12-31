"""28F. Similar pulse rates, distinct timing amplitudes."""
import csv
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from check import ROOT
ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
with (ROOT/"support-weak.csv").open() as f:
    rows = [r for r in csv.DictReader(f) if r["K"]=="0" and r["model"]=="resonant"]
fig = plt.figure(figsize=(13.7,6.2))
fig.text(.066,.9,"Nearly the same rates can obscure a different joint state",fontsize=19.3,weight="bold")
fig.text(.066,.821,"Three identical pulses, two empty oscillators. Both models agree to leading order as the pulse area shrinks.",fontsize=12.3,color=gray)
gs = fig.add_gridspec(1,2,left=.076,right=.958,wspace=.39,top=.67,bottom=.237)
a,b = [fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("Chance of transfer from vacuum",loc="left",fontsize=13,pad=14,weight="bold")
b.set_title("Size of the negative determinant",loc="left",fontsize=13,pad=14,weight="bold")
x = np.linspace(0,.7,501)
a.plot(x,np.sin(x)**2,color=blue,lw=2.5,label="Resonant pulse")
a.plot(x,1-np.exp(-x*x),ls="--",color=orange,lw=2.5,label="Exponential survival")
a.set(xlabel="Pulse area A (radians)",ylabel="Transfer probability",xlim=(0,.7),ylim=(0,.45))
a.legend(frameon=False,loc="upper left")
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
s = np.array([float(r["A"]) for r in rows])
d = [-float(r["direct_det"]) for r in rows]
b.loglog(s,s**16/1536,color=gray,lw=1.7,label="Leading term   A¹⁶ / 1536")
b.scatter(s,d,color=blue,s=36,zorder=4,label="Direct calculation")
b.set(xlabel="Pulse area A (log scale)",ylabel="Absolute determinant (log scale)",xlim=(.00008,1),ylim=(1.e-70,1.e-4))
b.set_yticks([10.**(-k) for k in [10,20,30,40,50,60,70]])
b.legend(frameon=False,loc="upper left",fontsize=10.6)
for ax in (a,b):
    ax.grid(axis="y",color="#d1dfe6",alpha=.55)
    ax.set_axisbelow(True)
fig.text(.066,.067,"The exponential model has zero determinant throughout. Its magnitude alone cannot determine how many trials a test would need.",color=gray,fontsize=10.8)
fig.savefig(ROOT/"support.png",dpi=155,facecolor="white")
