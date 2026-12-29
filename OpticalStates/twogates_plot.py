"""Cumulative clock differences and perfect Pauli partners."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,green,orange,blue,ink
from twogates import exact_clock

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.6))
fig.subplots_adjust(left=.086,bottom=.19,top=.76,right=.967,wspace=.33)
fig.text(.024,.91,"What can a clock leave out?",weight="bold",fontsize=19)
a.set_title("Early fraction at each deadline",loc="left",fontsize=13,pad=12)
b.set_title("A different pair with identical traces",loc="left",fontsize=13,pad=12)
t=np.linspace(-1.65,1.65,251)
D=read("twogates-pauli")
a.axvline(0,ls=":",color=ink,zorder=0)
for k,v,c,ls in [("A",2+1j,green,"-"),("B",2-1j,orange,"--")]:
    a.plot(t,[exact_clock(2+1j,v,z) for z in t],c=c,ls=ls,lw=2.4,label="Pulse "+k)
    a.scatter([0],[exact_clock(2+1j,v,0)],c=c,zorder=4)
    b.plot([float(x["t"]) for x in D],[float(x[k]) for x in D],ls=ls,
       lw=3.2 if k=="A" else 2.1,c=c,label="Partner "+k)
a.annotate("50.0%",xy=(0,.5),xytext=(-.8,.55),color=orange,
            arrowprops=dict(arrowstyle="-",color=orange))
a.annotate("36.2%",xy=(0,21/58),xytext=(.39,.28),color=green,
            arrowprops=dict(arrowstyle="-",color=green))
a.set(xlabel="Deadline / twice the width",ylabel="Probability of arriving by then",xlim=(-1.65,1.65),ylim=(-.01,1.02))
b.set(xlabel="Time / twice the width",ylabel="Time probability density",xlim=(-1.65,1.65),ylim=(0,None))
for ax in (a,b):
    ax.legend(loc="upper left",frameon=False)
fig.savefig(ROOT/"twogates.png",dpi=180)
