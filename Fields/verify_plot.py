"""Perfect calibration, oblique disagreement, and the range of allowed votes."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.4,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(a,b,c)=plt.subplots(1,3,figsize=(15.,6.2),gridspec_kw={"width_ratios":[.82,1.,1.]})
fig.subplots_adjust(left=.045,right=.969,bottom=.24,top=.703,wspace=.4)
fig.text(.04,.902,"A perfect check can miss the preparation",size=21,weight="bold")
fig.text(.04,.826,"Apply the same analyzer to three systems and keep the majority vote. Both preparations always win when the analyzer is aligned.",size=12.1,color=gray)
a.set_title("Three votes, one reading",loc="left",weight="bold",pad=16)
for j,(name,letters,color) in enumerate([("Three aligned","AAA",blue),("One plus a singlet","AAB",orange)]):
    y=2.-j*1.38
    a.text(0,y+.43,name,color=color,weight="bold",size=12)
    for i,letter in enumerate(letters):
        x=.27+i*.75
        a.scatter(x,y,s=810,color=color if letter=="A" else "white",edgecolor=color,lw=1.8)
        a.text(x,y,letter,color="white" if letter=="A" else color,ha="center",va="center",weight="bold",size=12)
    a.text(2.17,y,"→  A",color=ink,ha="left",va="center",weight="bold",size=14)
a.plot([.75,.75,2.03,2.03],[.32,.23,.23,.32],color=gray,lw=1)
a.text(1.39,.04,"Always opposite",ha="center",color=gray,size=10)
a.set(xlim=(-.09,2.96),ylim=(-.21,2.9))
a.axis("off")
data=np.genfromtxt(ROOT/"verify-angles.csv",delimiter=",",names=True)
x=data["p"]
b.set_title("Turn the analyzer",loc="left",weight="bold",pad=16)
b.plot(x,data["direct"],color=blue,lw=2.9,label="Three aligned")
b.plot(x,x,color=orange,lw=2.9,label="One plus a singlet")
b.plot([.8,.8],[.8,.896],color=ink,lw=1.5)
b.scatter([.8,.8],[.896,.8],color=[blue,orange],s=38,zorder=3)
b.annotate("89.6% vs 80%",xy=(.8,.85),xytext=(.49,.33),arrowprops=dict(arrowstyle="->",color=ink),weight="bold",size=10)
b.set(ylabel="Chance of a majority for A")
b.legend(frameon=False,fontsize=9.6,loc="upper left",borderpad=0)
c.set_title("What else could pass?",loc="left",weight="bold",pad=16)
c.fill_between(x,data["free_min"],data["free_max"],color="#c9d7e5",label="Any perfect passers")
c.fill_between(x,data["axial_min"],data["axial_max"],color="#008878",label="Axially symmetric")
c.plot(x,x,color=ink,linestyle=":",lw=1)
c.set(ylabel="Range of majority probabilities")
for p in (b,c):
    p.grid(color="#cdd7df",lw=.65,axis="y")
    p.set_axisbelow(True)
    p.set(xlim=(0,1),ylim=(-.01,1.025),xlabel="Single-system chance of A")
    p.xaxis.set_major_formatter(PercentFormatter(1,0))
    p.yaxis.set_major_formatter(PercentFormatter(1,0))
c.legend(frameon=False,fontsize=9.5,loc="upper left",borderpad=0)
fig.text(.04,.09,"Left panel shows one possible aligned readout. Swapping the last two votes in the singlet pair gives the same majority.",size=11.1)
fig.text(.04,.046,"Right panel allows any state that passes the aligned check. Green restricts to states unchanged by a turn about the original axis.",size=10.8,color=gray)
fig.savefig(ROOT/"verify.png",dpi=165)
