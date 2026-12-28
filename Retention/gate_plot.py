"""The two deadlines and where the light actually went."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import read,style,ink,blue,green,orange,gray,ROOT
from gate import theory

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,5.25))
fig.subplots_adjust(top=.72,bottom=.21,left=.082,right=.955,wspace=.31)
rows=read("gate-slots")[:4]
t=np.arange(4)
minus=np.array([float(r["minus"]) for r in rows])
plus=np.array([float(r["plus"]) for r in rows])
a.axvspan(2.5,3.5,color="#f3eae3")
a.bar(t,minus,color=green,width=.68,label="Watched port")
a.bar(t,plus,bottom=minus,color="#abcae1",width=.68,label="Other port")
a.set(xlim=(-.5,3.5),ylim=(0,.52),xticks=t,xticklabels=["1","2","3","4"],xlabel="Arrival slot",ylabel="Fraction of incident energy")
a.text(3,.38,"After\ngate",color=orange,ha="center",weight="bold")
a.legend(loc="upper left",frameon=False,fontsize=10)
a.set_title("One pulse chosen to hide before slot 4",loc="left",weight="bold",size=11.7,pad=12)
for left,right in ((2,3),(3,4),(4,4.7)):
    y=theory(3,left)
    b.plot([left,right],[y,y],color=green,lw=3)
    b.scatter([left],[y],c=green,zorder=5)
    if right<=4:
        b.scatter([right],[y],facecolors="white",edgecolors=green,s=48,zorder=5)
    b.text((left+right)/2,y+.012,f"{100*y:.2f}%",color=green,ha="center",weight="bold")
b.set(xlim=(1.96,4.76),ylim=(-.01,.191),xticks=[2,2.5,3,3.5,4,4.5],yticks=[0,.05,.1,.15],
      xlabel="Gate end in units of path delay",ylabel="Guaranteed fraction")
b.set_title("Worst case over all three-slot pulses",loc="left",weight="bold",size=11.7,pad=12)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis="y",alpha=.18)
fig.text(.042,.912,"How much light must one port reveal?",size=16,weight="bold")
fig.text(.042,.828,"Both paths meet the same surface. The detector reads only their difference.",color=gray)
fig.text(.042,.037,"Left, a fixed pulse with 4.95% in the first three green bars. Right, the minimizing pulse can change with the deadline.",color=gray,size=10)
fig.savefig(ROOT/"gate.png",dpi=180)
