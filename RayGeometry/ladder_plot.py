"""Show the two energy ladders and the test that separates them."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, blue, green, gray, orange, ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.9),gridspec_kw={"width_ratios":[1.13,1]})
fig.subplots_adjust(left=.065,right=.975,bottom=.15,top=.78,wspace=.28)
fig.text(.044,.923,"Same spring energy, different chance of finding the vacuum",fontsize=16,weight="bold")
a.set_title("Links in the two sources",loc="left",fontsize=12,pad=16)
for xs,ys,c,lab in [([0,1,2,3,4],[0,1,2,3,4],blue,"One state per level"),
                    ([5.5,6.5,7.5,8.5,9.5,10.5,11.5],[0,1,2,1,2,3,4],green,"Repeated levels 1 and 2")]:
    a.plot(xs,ys,"-",lw=2,color=c)
    a.scatter(xs,ys,color=c,s=58,zorder=4)
    a.text(np.mean(xs),4.6,lab,ha="center",size=10.5,color=c)
    a.text(xs[0],-.46,"0",ha="center",color=c)
    a.text(xs[-1]+.36,4.25,"…",ha="center",color=c)
a.plot([7.5,8.5],[2,1],lw=3,color=orange,zorder=3)
for x,y,s in [(6.5,1,"a"),(7.5,2,"c"),(8.5,1,"b₁"),(9.5,2,"b₂"),(10.5,3,"b₃")]:
    a.text(x,y+(.36 if x<8 else -.49),s,ha="center",color=ink,fontsize=11)
a.set(xlim=(-.8,12.35),ylim=(-.63,4.98),yticks=range(5),xticks=[],ylabel="Free energy level",xlabel="Each dot is a different state")
a.spines["bottom"].set_visible(False)
a.grid(axis="y",alpha=.13)
b.set_title("Remove the force and read the energy",loc="left",fontsize=12,pad=16)
rows=read("ladder-data")
for case,c,lab in [("usual",blue,"One state per level"),("fold",green,"Repeated levels")]:
    data=[r for r in rows if r["case"]==case]
    b.plot([float(r["r"]) for r in data],[float(r["vacuum"]) for r in data],color=c,label=lab,lw=2.4)
    for x in (.5,1):
        y=next(float(r["vacuum"]) for r in data if float(r["r"])==x)
        b.scatter([x],[y],s=25,c=c,zorder=3)
b.annotate("0.37",xy=(1,.368),xytext=(1.23,.48),color=blue,arrowprops=dict(color=blue,arrowstyle="-"))
b.annotate("0.30",xy=(1,.298),xytext=(.54,.17),color=green,arrowprops=dict(color=green,arrowstyle="-"))
b.set(xlim=(0,2),ylim=(-.01,1.03),xlabel="Force magnitude",ylabel="Vacuum probability")
b.legend(loc="upper right",fontsize=10,frameon=False)
b.grid(axis="y",alpha=.13)
fig.savefig(ROOT/"ladder.png",dpi=180)
