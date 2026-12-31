"""The gap between returning one known pair and the whole clock."""
from math import pi,cos,sin
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,gray,ink,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.3),gridspec_kw={"width_ratios":[1.19,1]})
fig.subplots_adjust(left=.081,right=.967,wspace=.27,top=.683,bottom=.2)
fig.text(.036,.911,"The best reversal depends on who knows the pair",fontsize=17,weight="bold")
fig.text(.036,.832,"Three arrival times. One patch of the recorder is out of reach. The two devices have identical raw signals.",color=gray)
a.set_title("What can one fixed recovery achieve?",loc="left",weight="bold",fontsize=12,pad=12)
a.set_xlabel("Best contrast with pair supplied (%)",labelpad=8)
a.set_ylabel("Best contrast with pair hidden (%)")
x=np.linspace(.5,1,800)
lo=1.5*x-.5
hi=.25+sin(pi/3)*np.sqrt(x*x-.25)
a.fill_between(x*100,lo*100,hi*100,color=blue,alpha=.14)
a.plot(x*100,lo*100,c=blue,lw=2.1)
a.plot(x*100,hi*100,c=green,lw=2.1)
a.plot(x*100,x*100,c=gray,lw=1.45,ls="--")
a.set_xlim(49,100.8)
a.set_ylim(20,103)
a.set_yticks([25,50,75,100])
a.text(51,80,"If the pair were supplied",color=gray,fontsize=10)
a.plot([62.5,62.5],[43.75,57.476],c=ink,lw=1.4)
rec=[r for r in read("patch-data") if r["n"]=="3" and r["t"]=="0.25"]
for j,(r,color) in enumerate(zip(rec,(blue,green))):
    y=float(r["common"])*100
    a.scatter([62.5],[y],c=color,s=45,zorder=5)
    a.text(64 if j==0 else 51.5,y+(-5.7 if j==0 else 6),f"{y:.2f}%",color=color,weight="bold",fontsize=10)
    heights=[50*(1+float(r[key])) for key in ("raw","tagged","common","all_access")]
    b.barh(np.arange(4)+.165*(1-2*j),heights,height=.3,color=color,label=("Device A","Device B")[j])
    for k,h in enumerate(heights):
        if k==2 or j==0:
            b.text(h-2,k+(.165*(1-2*j) if k==2 else .165),f"{h:.2f}%",color="white",
                   va="center",ha="right",weight="bold",fontsize=9)
a.text(77,35,"Attainable\ninterval in blue",color=gray,fontsize=10)
b.set_title("Where does the light go?",loc="left",weight="bold",fontsize=12,pad=12)
b.set_xlim(0,101)
b.set_ylim(-.49,4.05)
b.set_yticks(range(4),["Raw","Pair given","Pair hidden","Full access"],fontsize=10)
b.set_xlabel("Ideal bright output (%)",labelpad=8)
b.legend(loc="upper left",ncol=2,frameon=False,fontsize=10)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=5)
    ax.grid(axis="y" if ax is a else "x",alpha=.15)
    ax.spines["left"].set_visible(False)
fig.text(.036,.042,"Contrast is bright minus dark. Both recorders are reversible when all patches are available.",fontsize=10,color=gray)
fig.savefig(ROOT/"patch.png",dpi=180)
