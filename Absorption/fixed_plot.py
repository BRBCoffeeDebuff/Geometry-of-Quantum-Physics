"""Long-run rate, widths, and the finite-string reversal."""
from common import ROOT,read,style,ink,blue,green,orange,gray
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.6))
g=[r for r in read("fixed-data") if r["N"]=="1"]
points=[r for r in g if int(r["q"])>=3]
a.scatter([int(t["a"])/int(t["q"]) for t in points],
          [float(t["rate"]) for t in points],s=26,color=blue,alpha=.78)
a.scatter([0,1],[.25,.25],color=orange,s=48)
a.scatter([.5],[.5],color=green,s=60)
a.annotate("Midpoint, 0.50",(.5,.5),(.51,.53),color=green,ha="center")
a.set(ylim=(.20,.58),xticks=[0,.25,.50,.75,1],xlabel="Fixed gain above the low color (gap units)",
      ylabel="Long-run factor per pulse")
a.set_title("One-gap clock, rational settings",loc="left",fontweight="bold",pad=14)
for code,c,marker,title in [("0",orange,"o","Low color"),("1/2",green,"s","Midpoint"),
                            ("1/3",blue,"^","One-third offset")]:
    rows=[t for t in read("fixed-control") if t["width"]=="1" and t["r"]==code and
          t["E"]=="5" and t["case"]=="full"]
    x=np.array([int(t["k"]) for t in rows])
    y=np.array([float(t["correct"]) for t in rows])**(1/x)
    b.plot(x,y,color=c,lw=2,marker=marker,label=title,ms=6)
b.set(xticks=x,xlabel="Pulses per complete record",ylim=(.30,.70),
      ylabel="Complete success raised to 1 / length")
b.legend(frameon=False,loc="upper right",fontsize=10)
b.set_title("A short run can favor the endpoint",loc="left",fontweight="bold",pad=14)
fig.subplots_adjust(wspace=.26,left=.075,bottom=.17,top=.86,right=.98)
fig.savefig(ROOT/"fixed.png",dpi=180)
