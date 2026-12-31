"""37Y. Display both the lost area and the apparently accurate frequency range."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.55),layout="constrained")
p=read("poles-data")
for rate,color,title in [(0,gray,"Perfect integrator"),(.1,green,"Decay rate 0.1"),(1,orange,"Decay rate 1")]:
    rows=[r for r in p if float(r["gap_ratio"])==1 and float(r["rate"])==rate]
    a.plot([float(r["move"]) for r in rows],[float(r["from_rest"]) for r in rows],"o-",ms=5,
           color=color,label=title)
a.annotate("0.219",xy=(1,.219),xytext=(.10,.16),arrowprops=dict(arrowstyle="->",color=orange),color=orange)
a.set(xscale="log",ylabel="Signed area of a unit square",xlabel="Duration per move, with the same pause")
a.legend(frameon=False,fontsize=9,loc="center left",bbox_to_anchor=(.01,.37))
a.set_title("Slower moves reveal the leak",loc="left",pad=12)
w=np.logspace(-1,2,301)
b.axvspan(10,100,color="#e0eee8")
b.plot(w,w*w/(1+w*w),color=blue,lw=2)
p=read("poles-band")
b.scatter([float(r["omega"]) for r in p],[float(r["integrated"]) for r in p],color=blue,s=32)
b.text(30,.44,"Less than\n1% loss",ha="center",color=green)
b.set(xscale="log",xlabel="Angular frequency / decay rate",ylabel="Fraction of oriented area")
b.set_title("A limited test band can look exact",loc="left",pad=12)
for ax in (a,b):
    ax.set_ylim(-.04,1.08)
fig.savefig(ROOT/"poles.png",dpi=180)
