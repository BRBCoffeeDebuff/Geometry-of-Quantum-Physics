"""27Y. A clock between samples, and the optimized one-erasure tradeoff."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from ticker import floor
from join import ROOT

ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":10.8, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
fig = plt.figure(figsize=(14.8, 6.95))
fig.text(.068, .911, "A clock can pass every check while missing the phase in between", fontsize=21, weight="bold")
fig.text(.068, .84, "Independent rotations can reproduce one tick. A joint rotation also tracks the phase between ticks.", fontsize=13, color=gray)
gs = fig.add_gridspec(1,2,left=.075,right=.965,wspace=.265,top=.683,bottom=.242)
a,b = (fig.add_subplot(gs[i]) for i in range(2))
for ax,title in [(a,"1   Look halfway through one tick"), (b,"2   Optimize the independent rotations")]:
    ax.set_title(title,loc="left",pad=18,weight="bold",fontsize=13)
    ax.grid(axis="y",color="#dfe7ea")
    ax.set_axisbelow(True)
data = np.genfromtxt(ROOT/"ticker-scan.csv",delimiter=",",names=True,dtype=None,encoding="utf8")
for key,col,ls in [("wrong",gray,"--"),("product",orange,"-"),("joint",green,"-")]:
    d = data[(data["case"]=="flat") & (data["tag"]==0) & (data["field"]==key)]
    a.plot(2*d["angle_pi"],d["echo"],lw=2.9 if ls=="-" else 1.8,color=col,ls=ls)
a.set(xticks=[0,.25,.5,.75,1],xticklabels=["0","¼","½","¾","1"],ylim=(-.045,1.08),
      xlim=(-.03,1.03),yticks=[0,.25,.5,.75,1],xlabel="Fraction of a tick",ylabel="Probability of matching the target")
a.yaxis.set_major_formatter(PercentFormatter(1))
a.text(.5,.902,"Joint control",ha="center",color=green,weight="bold")
a.text(.5,.54,"Independent controls",ha="center",color=orange,weight="bold")
a.annotate("25%", xy=(.5,.25), xytext=(.5,.395), ha="center",color=orange,weight="bold",
           arrowprops=dict(arrowstyle="->",lw=1.4,color=orange))
a.annotate("One sign reversed", xy=(.4,.023), xytext=(.04,.069),color=gray,fontsize=10.1,
           arrowprops=dict(arrowstyle="->",color=gray))
a.scatter([.5],[.25],s=45,color=orange,zorder=5)
grid = np.genfromtxt(ROOT/"ticker-grid.csv",delimiter=",",names=True)
b.scatter(grid["fidelity"],grid["fit"],s=13,alpha=.33,color=blue,lw=0)
x = np.linspace(.25,1,1001)
b.plot(x, [floor(y) for y in x], color=orange, lw=3.1)
b.scatter([.75,1],[0,1],color=orange,s=52,zorder=5)
b.set(xticks=[.25,.5,.75,.9,1], xlim=(.235,1.019), ylim=(-.045,1.08),
      yticks=[0,.25,.5,.75,1], xlabel="Entanglement fidelity after one loss",
      ylabel="Smallest initial clock error (squared)")
b.xaxis.set_major_formatter(PercentFormatter(1))
b.text(.29,.85,"Each dot is one encoding",color=blue,weight="bold")
b.text(.29,.76,"The curve is the exact lower bound.",color=gray)
b.annotate("Exact clock limit",xy=(.75,.0),xytext=(.32,.37),color=orange,weight="bold",
           arrowprops=dict(arrowstyle="->",color=orange))
fig.text(.068,.064,"The first test uses the perfectly recoverable encoding. The second varies the encoding and measures the initial error per squared angle.",fontsize=11.4,color=gray)
fig.savefig(ROOT/"ticker.png",dpi=165)
