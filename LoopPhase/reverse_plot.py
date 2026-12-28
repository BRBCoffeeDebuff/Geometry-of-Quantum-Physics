"""Phase groups and the cost of one call to the forward device."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,ink,blue,orange,gray,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.45),gridspec_kw={"width_ratios":[1.12,1]})
fig.subplots_adjust(left=.185,right=.941,bottom=.18,top=.714,wspace=.35)
fig.text(.025,.912,"How much of a six-bin wave must we reverse?",fontsize=17,weight="bold")
fig.text(.025,.836,"The same identity gate is used on the right. The circuit must work even when the gate is unknown.",color=gray)
rows=[r for r in read("reverse-data") if r["device"]=="wire"][::-1]
n=len(rows)
for ax in (a,b):
    ax.set_ylim(-.7,n-.27)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0,pad=7)
    ax.set_yticks(np.arange(n))
    ax.set_axisbelow(True)
a.set_title("Which bins can interfere?",loc="left",fontsize=12,weight="bold")
a.set_yticklabels(["Separate bins","Three pairs","Three groups","Two triples","All together"])
a.set_xticks(np.arange(6),np.arange(1,7))
a.set_xlim(-.6,5.6)
a.set_xlabel("Arrival bin",labelpad=7)
for i,r in enumerate(rows):
    start=0
    for j,L in enumerate(map(int,r["blocks"].split("+"))):
        a.barh(i,L-.11,left=start-.445,height=.59,color=(blue,green,orange)[j%3])
        a.scatter(start+np.arange(L),[i]*L,color="white",s=28)
        start+=L
b.set_title("Mean launches per success",loc="left",fontsize=12,weight="bold")
b.set_yticklabels([])
b.set_xlim(0,39)
b.set_xticks([0,6,12,18,24,30,36])
b.set_xlabel("Launches",labelpad=7)
b.grid(axis="x",alpha=.2)
for i,r in enumerate(rows):
    value=1/float(r["success"])
    b.barh(i,value,color=ink,height=.55)
    b.text(value+.65,i,f"{value:.0f}",va="center",color=ink,weight="bold")
fig.savefig(ROOT/"reverse.png",dpi=180)
