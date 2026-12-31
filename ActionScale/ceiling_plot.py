"""Plot the sharp fixed-pulse calculation and a version with source margin."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.25),gridspec_kw=dict(width_ratios=[1.04,1]))
fig.subplots_adjust(left=.076,right=.962,top=.72,bottom=.17,wspace=.31)
fig.text(.044,.91,"How much action can a phase-insensitive recorder credit?",size=16.7,weight="bold")
fig.text(.044,.82,"Every prefix carries half of the allowed action. Allowing a small phase error matters most for the faster oscillations.",color=gray)
data=read("ceiling-data")
for eps,color,mark in ((.1,gray,"s"),(.05,orange,"o"),(.02,blue,"^"),(.01,green,"D")):
    c=[r for r in data if float(r["epsilon"])==eps]
    a.plot([float(r["k"]) for r in c],[float(r["upper"]) for r in c],
           color=color,marker=mark,lw=2,label=f"{eps:.0%} tolerance")
a.set(xlim=(-.13,3.14),ylim=(-.01,.57),xlabel="Oscillation rate in logarithmic time",ylabel="Maximum credit as a share of the budget")
a.yaxis.set_major_formatter(PercentFormatter(1,0))
a.set_title("Exact ceiling estimated for six fixed pulses",size=12,pad=11)
a.legend(frameon=False,loc="lower right",fontsize=10)
a.annotate("13.29%",xy=(.5,.133),xytext=(.0,.31),size=11,color=orange,
           arrowprops=dict(arrowstyle="->",color=orange))
d=[r for r in read("ceiling-design") if r["scale"]=="0.96"]
y=[float(d[0]["past"])]+[float(r["after"]) for r in d]
c=[v+i*.05 for i,v in enumerate(y)]
x=np.arange(3)
b.bar(x,y,color=blue,label="Remaining past action",width=.57)
b.bar(x,np.array(c)-y,bottom=y,color=orange,label="Accumulated tolerance",width=.57)
b.set_xticks(x,labels=["Original","One turn","Two turns"])
b.set(xlim=(-.54,2.56),ylim=(0,.58),ylabel="Upper bound on original credit")
b.set_title("A test with room to spare at the source",size=12,pad=11)
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.legend(frameon=False,loc="upper right",fontsize=10)
for i,v in enumerate(c):
    b.text(i,v+.018,f"{v:.2%}",ha="center",weight="bold",color=ink)
b.set_xlabel("Primary pulse, 5% tolerance per turn")
fig.savefig(ROOT/"ceiling.png",dpi=180)
