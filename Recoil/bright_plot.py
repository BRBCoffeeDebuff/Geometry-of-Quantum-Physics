"""28B. Compare a retuned link to the shift it was meant to replace."""
import csv
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from check import ROOT

ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":11, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
with (ROOT/"bright-data.csv").open() as f:
    rows = list(csv.DictReader(f))
fig = plt.figure(figsize=(13.4,6.1))
fig.text(.065,.9,"The same transfer, a different return", fontsize=21,weight="bold")
fig.text(.065,.825,"Calibrate the oscillator once with one stored step. Keep the reset and both links symmetric.", fontsize=12.5,color=gray)
gs = fig.add_gridspec(1,2,left=.075,right=.965,wspace=.32,top=.68,bottom=.23)
a,b = [fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("One stored step, long pulse  (T = 128)", loc="left", weight="bold", fontsize=13,pad=13)
b.set_title("Changed storage, short pulse  (T = 8)", loc="left", weight="bold", fontsize=13,pad=13)
for label,color,title in (("target",blue,"Equal steps"),("fixed",orange,"Oscillator")):
    r = next(r for r in rows if r["label"]==label and r["K"]=="1" and r["T"]=="128")
    x = np.linspace(0,2*np.pi,301)
    y = float(r["C90"])+.5*float(r["delta"])*np.cos(x)
    a.plot(x,y,color=color,lw=2.6)
    a.scatter([0,np.pi/2,np.pi], [float(r[k]) for k in ("C0","C90","Cpi")],color=color,s=40,zorder=4)
    a.text(np.pi,.5-float(r["delta"])/2+.032 if label=="fixed" else .176,
           title,ha="center",color=color,weight="bold")
a.set(xticks=np.arange(5)*np.pi/2, xticklabels=["0","π/2","π","3π/2","2π"],
      xlabel="Relative phase before reset",ylabel="Central return",ylim=(.115,.83))
s = [r for r in rows if r["label"]=="fixed" and r["T"]=="8"]
k = [int(r["K"]) for r in s]
p = [float(r["b"]) for r in s]
b.axhline(float(next(r for r in rows if r["T"]=="8" and r["label"]=="target")["b"]),color=blue,lw=2)
b.scatter(k,p,s=75,color=orange,zorder=4)
b.text(3.9,1.03,"Equal steps",color=blue,weight="bold")
b.text(4.4,.55,"Oscillator",color=orange,weight="bold")
b.annotate("Calibration", (1,p[1]), (.22,.7),arrowprops=dict(arrowstyle="->",color=gray),color=gray)
b.set(xticks=k,xlabel="Steps initially shared by the receivers",ylabel="Source transfer",ylim=(.4,1.095))
for ax in (a,b):
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis="y",color="#d1dfe6",alpha=.6)
    ax.set_axisbelow(True)
fig.text(.065,.065,"Calculated probabilities  •  Coherent, equally populated receivers  •  Dots show direct propagation. Lines show the symmetric model.", color=gray,fontsize=10.3)
fig.savefig(ROOT/"bright.png",dpi=155,facecolor="white")
