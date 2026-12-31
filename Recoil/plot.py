"""28A. The two different readings of the one-step receiver."""
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
from check import ROOT

ink, blue, orange, gray, green = "#12394c", "#355f99", "#b74416", "#546d7a", "#067363"
plt.rcParams.update({"font.size":10.5, "axes.spines.top":False, "axes.spines.right":False,
                     "text.color":ink, "xtick.color":ink, "ytick.color":ink,
                     "axes.labelcolor":ink, "axes.edgecolor":ink})
fig = plt.figure(figsize=(16, 6.7))
fig.text(.05,.915,"Can the final count tell which receiver gained one step?",fontsize=21,weight="bold")
fig.text(.05,.84,"The two receivers initially share one stored step. A source adds one more. Read the numbers or let the wave return.",fontsize=12.2,color=gray)
gs = fig.add_gridspec(1,3,left=.062,right=.965,wspace=.38,top=.674,bottom=.256,
                      width_ratios=(.9,1.,1.08))
a,b,c = (fig.add_subplot(gs[i]) for i in range(3))
for ax,title in zip([a,b,c], ["1   Read the final numbers", "2   Vary the relative phase", "3   Change the reader"]):
    ax.set_title(title,weight="bold",loc="left",pad=19,fontsize=12)
    ax.set_axisbelow(True)
    ax.grid(axis="y",color="#dfe7ea")
def data(key):
    return np.genfromtxt(ROOT/(key+".csv"),delimiter=",",names=True,dtype=None,encoding="utf8")
sector = data("sector")
for col, color, label in [(1,blue,"1 gained"),(2,orange,"2 gained")]:
    arm = sector[(sector["case"]=="tie") & (sector["source"]==0) & (sector["column"]==col)]
    a.bar(arm["first"]+(-.18 if col==1 else .18),arm["forward"]/sum(arm["forward"]),
          width=.34,color=color,label=label)
a.set(xlim=(-.6,2.6),ylim=(0,.79),yticks=[0,.25,.5,.75],xticks=[0,1,2],
      xticklabels=["0, 2","1, 1","2, 0"],ylabel="Conditional probability",xlabel="Final counts in receivers 1 and 2")
a.yaxis.set_major_formatter(PercentFormatter(1))
a.legend(loc="upper center",ncol=2,frameon=False,fontsize=10)
a.annotate("Ambiguous", (1,.5),(1,.58),ha="center",weight="bold",color=ink,
           arrowprops=dict(arrowstyle="->",color=gray))
f = np.linspace(0., 1., 300)
sweeps = data("sweep")
for key,color in [("tie",blue),("number",orange)]:
    row = sweeps[sweeps["case"]==key][0]
    b.plot(f,.5*((row["C0"]+row["Cpi"])+row["contrast"]*np.cos(2*np.pi*f)),lw=2.5,color=color)
b.set(xlim=(0,1),ylim=(0,1),xticks=[0,.25,.5,.75,1],xticklabels=["0","¼","½","¾","1"],
      yticks=[0,.25,.5,.75,1],ylabel="Central return probability",xlabel="Relative phase (turns)")
b.yaxis.set_major_formatter(PercentFormatter(1))
b.text(.5,.81,"Coherent preparation",color=blue,weight="bold",ha="center")
b.text(.5,.55,"Known initial counts",color=orange,ha="center",weight="bold",fontsize=9.8)
b.text(.5,.13,"50 percentage points",color=blue,weight="bold",ha="center")
curve = data("curve")
sel = curve[curve["length"]==2]
y = np.linspace(0,.5,300)
c.plot(y,(1+np.sqrt(1-y*y))/2,color=green,lw=2.6)
c.plot(sel["V"],sel["success"],color=blue,lw=2.6)
c.scatter([.5,.5],[.75,.5+np.sqrt(3)/4],color=[blue,green],s=56,zorder=4)
c.set(xlim=(0,.56),ylim=(.667,1.04),xticks=[0,.1,.2,.3,.4,.5],yticks=[.7,.8,.9,1],
      xlabel="Interference contrast for a complete transfer",ylabel="Best chance to identify the port")
c.yaxis.set_major_formatter(PercentFormatter(1))
c.text(.26,1.01,"Coherent readout",color=green,ha="left",weight="bold",fontsize=10.)
c.text(.467,.887,"93.3%",color=green,ha="left",weight="bold")
c.text(.49,.713,"75%",color=blue,ha="left",weight="bold")
c.text(.19,.804,"Counts alone",color=blue,weight="bold")
fig.text(.05,.063,"Port comparisons assume equal prior chances. The dots use the same initial state. Only the final measurement changes.",fontsize=11.5,color=gray)
fig.savefig(ROOT/"recoil.png",dpi=165)
