"""30N. The edge constraint in a binary classical field model."""
from common import ROOT,read,style,ink,blue,green,orange,gray
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.9),gridspec_kw={"width_ratios":[.93,1.07]})
a.set_title("One draw of the common randomness",loc="center",fontweight="bold",pad=13)
xy=np.array([[0,1.24],[-.98,-.42],[.98,-.42]])
for i,j in ((0,1),(0,2),(1,2)):
    x,y=xy[[i,j]].T
    a.plot(x,y,lw=3,color=green if i==0 else orange,ls="-" if i==0 else "--")
for j,(x,y) in enumerate(xy):
    a.add_patch(Circle((x,y),.25,color=blue if j==0 else "#d8e5ec",zorder=3))
    a.text(x,y,"Yes" if j==0 else "No",color="white" if j==0 else ink,
           fontweight="bold",ha="center",va="center")
for sign in (-1,1):
    a.text(.75*sign,.51,"One click",ha="center",color=green,rotation=-59*sign,
           backgroundcolor="white")
a.text(0,-.65,"Both silent",ha="center",color=orange,fontweight="bold")
a.text(0,-1.00,"Only two of three pairs succeed.",ha="center",color=gray)
a.set(aspect="equal",xlim=(-1.65,1.65),ylim=(-1.15,1.64))
a.axis("off")
t=sorted((r for r in read("locality-data") if r["profile"]=="equal"),key=lambda z:int(z["m"]))
m=[int(z["m"]) for z in t]
x=np.linspace(2,9,300)
b.fill_between(x,0,2/x,color="#def1eb")
b.plot(x,2/x,color=green,lw=2,label="Exact local construction")
b.scatter(m,[float(z["optimized_scale"]) for z in t],color=ink,s=30,zorder=3,label="Independent search")
b.plot([4],[.75],"*",ms=15,color=orange,label="Four-station target")
b.set_title("How many lamps can share the rule?",loc="left",fontweight="bold",pad=13)
b.text(5.7,.58,"Local field alone\ncannot reproduce every split",ha="center",color=orange)
b.text(4.5,.135,"Exact imitation possible",color=green,ha="center")
b.legend(loc="upper right",fontsize=10,frameon=False)
b.set(xticks=range(2,10),xlabel="Number of possible recipients",
      ylabel="Common efficiency",ylim=(0,1.07),xlim=(1.85,9.15))
fig.subplots_adjust(wspace=.15,left=.04,right=.98,top=.86,bottom=.16)
fig.savefig(ROOT/"locality.png",dpi=180)
