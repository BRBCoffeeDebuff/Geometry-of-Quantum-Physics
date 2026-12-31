"""31U. Timing laws and the two independent consistency checks."""
from common import ROOT,read,style,gray,green,blue,orange,ink
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.85,6.15),gridspec_kw=dict(width_ratios=(1.1,1)))
fig.subplots_adjust(left=.083,right=.963,bottom=.235,top=.72,wspace=.30)
fig.text(.04,.922,"Does a silent first half leave a fresh start?",weight="bold",size=16)
fig.text(.04,.847,"Three models each give one report and split a balanced packet evenly. They disagree on when the report comes.",color=gray)
rows=read("silent-curves")
data=read("silent-data")
for j,(key,desc,col,ls) in enumerate((("weight","Squared length",green,"-"),("smooth","Smooth threshold",orange,"--"),("half","Half restart only",blue,"-."))):
    r=[v for v in rows if v["law"]==key]
    a.plot([float(v["x"]) for v in r],[float(v["early"]) for v in r],label=desc,color=col,lw=2.45,ls=ls)
    d=next(v for v in data if v["law"]==key and v["detector"]=="ideal")
    v=np.array([float(d["early_A"]),2*float(d["middle_Y"])])
    x=np.arange(2)+(j-1)*.235
    b.bar(x,v,color=col,width=.216)
    for pos,y in zip(x,v):
        b.text(pos,y+.012,f"{100*y:.1f}%",ha="center",size=9.2,color=col)
a.set(xlim=(0,1),ylim=(0,1),xlabel="Fraction of packet weight already received",ylabel="Chance of a report by that time")
a.set_title("When does the detector fire?",loc="left",size=12,weight="bold",pad=14)
a.legend(loc="upper left",frameon=False,fontsize=9.4)
b.set(xticks=[0,1],xticklabels=["A first in A H Y","Twice Y in H Y A"],ylim=(0,.57),xlim=(-.53,1.53),yticks=[0,.1,.2,.3,.4,.5],yticklabels=["0","10%","20%","30%","40%","50%"])
b.set_title("Same three pulses, two orders",loc="left",size=12,weight="bold",pad=14)
b.axhline(1/3,ls=":",lw=1.3,color=green,zorder=-1)
fig.text(.04,.095,"The weights are A = ⅓, H = ½ and Y = ⅙. After silence through H, Y makes up one third of the remaining packet.",color=gray,size=10.2)
fig.text(.04,.049,"The two blue bars agree, yet both miss one third. A separate check that swaps A with the whole H Y block rules this model out.",color=gray,size=10.2)
fig.savefig(ROOT/"silent.png",dpi=180)
