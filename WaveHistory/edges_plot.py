"""27X. Which timing pairs can a restricted boundary preserve?"""
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import Circle
import numpy as np
from join import ROOT

ink, blue, orange, gray, green = "#16394e", "#315c92", "#b54016", "#506878", "#007965"
plt.rcParams.update({"font.size":10.5, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
data = np.genfromtxt(ROOT/"edges-fringes.csv", delimiter=",", names=True, dtype=None, encoding="utf8")
data = data[(data["erased"]=="C") & (data["phase"]==0) & (data["angle_pi"]==0)]
fig = plt.figure(figsize=(15.6, 6.65))
fig.text(.043, .91, "Which times can still interfere when one output is lost?", fontsize=21, weight="bold")
fig.text(.043, .84, "Two encodings agree on every cut spectrum of the same reference experiment. Their surviving timing pairs differ.", fontsize=12.3, color=gray)
gs = fig.add_gridspec(1, 3, left=.043, right=.97, wspace=.4, top=.682, bottom=.24,
                      width_ratios=(.96, 1., 1.07))
a, b, c = [fig.add_subplot(gs[i]) for i in range(3)]
for ax, title in zip([a,b,c], ["1   Keep the same graph", "2   Change the encoding", "3   Recombine times 0 and 1"]):
    ax.set_title(title, loc="left", pad=19, weight="bold", fontsize=12)
a.set(xlim=(0,1), ylim=(0,1))
a.axis("off")
for x,y,label,col in ((.19,.54,"R",blue), (.81,.89,"A",green), (.81,.54,"B",green), (.81,.19,"C",gray)):
    a.plot([.47,x],[.54,y],lw=2.6,color=col,ls="--" if label=="C" else "-",zorder=1)
    a.add_patch(Circle((x,y), .074, color=col,zorder=2))
    a.text(x,y,label,color="white",ha="center",va="center",weight="bold",fontsize=13,zorder=3)
a.text(.175,.38,"Reference",ha="center",color=blue,weight="bold")
a.text(.801,.713,"Keep both",ha="center",color=green,weight="bold")
a.text(.81,.018,"Discard",ha="center",color=gray,weight="bold")
a.scatter(.47,.54,s=710,color=ink,marker="s",zorder=3)
a.text(.47,.54,"V",color="white",weight="bold",ha="center",va="center",fontsize=12,zorder=4)
a.text(.47,.678,"Encode",ha="center",color=ink,weight="bold")
b.axis("off")
b.set(xlim=(0,2),ylim=(-.2,7.4))
for col, (case,title) in enumerate([("aligned","First"),("turned","Second")]):
    rows = data[data["case"] == case]
    b.text(col+.56,7.01,title,weight="bold",ha="center",va="center",color=[blue,orange][col],fontsize=11.2)
    for i, row in enumerate(rows):
        y = 5.98-i*1.03
        perfect = row["visibility"] > .999
        b.add_patch(plt.Rectangle((col+.11,y-.48),.9,.93,color=([blue,orange][col] if perfect else "#e9eff2")))
        b.text(col+.56,y,format(row["visibility"],".0%"),ha="center",va="center",
               color="white" if perfect else ink,weight="bold" if perfect else "normal",fontsize=11.5)
        if not col:
            b.text(.015,y,f"{row['s']} + {row['t']}",ha="right",va="center",weight="bold")
b.text(1.05,-.18,"Interference visibility by timing pair",ha="center",va="center")
phi = np.linspace(0,2,301)
c.grid(axis="y",color="#dee7ea")
for case,col in [("aligned",blue),("turned",orange)]:
    contrast = data[(data["case"]==case) & (data["s"]==0) & (data["t"]==1)]["visibility"][0]
    c.plot(phi,.5*(1+contrast*np.cos(np.pi*phi)),color=col,lw=2.7)
    c.scatter(1,.5*(1-contrast),s=50,color=col,zorder=5)
c.set(xticks=[0,.5,1,1.5,2], xticklabels=["0","¼","½","¾","1"], xlabel="Relative phase (turns)",
      yticks=[0,.25,.5,.75,1], ylabel="Probability of the plus result",xlim=(-.04,2.04),ylim=(-.06,1.065))
c.yaxis.set_major_formatter(PercentFormatter(1))
c.annotate("10%", (1,.1), (1,.285), ha="center",color=orange,weight="bold",
           arrowprops=dict(arrowstyle="->",color=orange))
c.annotate("0%", (1,0), (1.61,.041), ha="center",color=blue,weight="bold",
           arrowprops=dict(arrowstyle="->",color=blue))
fig.text(.043,.064,"Every pair of outputs still identifies a single input time perfectly. The interference test asks what happens to a superposition.",color=gray,fontsize=11.6)
fig.savefig(ROOT/"edges.png",dpi=165)
