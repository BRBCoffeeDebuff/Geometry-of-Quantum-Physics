"""The joint event tests an amplitude direction, with a small absolute efficiency."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray,ink

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,4.85),gridspec_kw={"width_ratios":[1,1.28]})
fig.subplots_adjust(left=.04,right=.97,top=.76,bottom=.18,wspace=.3)
fig.suptitle("A six-port measurement sees a quarter-turn",x=.034,y=.96,ha="left",weight="bold",fontsize=17)
a.set(xlim=(-.12,1.04),ylim=(-.18,1.02))
a.axis("off")
a.set_title("A    Require one unit at every exit",loc="left",weight="bold",pad=12)
a.text(.03,.92,"Inputs",weight="bold",fontsize=10)
a.text(.91,.92,"Exits",ha="center",weight="bold",fontsize=10)
for j,(y,label) in enumerate(zip([.72,.49,.26,.03],["Signal 1","Signal 2","Reference","Four units"])):
    color = [blue,green,orange,gray][j]
    a.text(.27,y,label,ha="right",va="center",color=color)
    a.plot([.30,.42],[y,y],color=color,lw=2)
a.fill_between([.42,.72],-.05,.83,color="#e7f0f4")
a.text(.57,.40,"Passive\nmixer",ha="center",va="center",weight="bold",color=ink)
for y in np.linspace(.77,.00,6):
    a.plot([.72,.867],[y,y],color=ink,lw=1.6)
    a.scatter(.91,y,s=285,c=ink)
    a.text(.91,y,"1",ha="center",va="center",color="white",weight="bold",fontsize=9)
a.text(.41,-.19,"Two further inputs are empty",ha="center",color=gray,fontsize=10)
rows = read("rays-phase")
for tag,c,lab in [('sign',green,'Reversed quadratic sign'),('dephased',gray,'Phase erased'),('aligned',blue,'Calibrated')]:
    b.plot([float(r["phase_pi"]) for r in rows],[1000*float(r[tag]) for r in rows],
           label=lab,lw=2.5,c=c,ls="--" if tag=="dephased" else "-")
b.set(ylim=(-.12,3.6),xlim=(0,1),xticks=[0,.25,.5,.75,1],xlabel="Phase of signal 1 (half-turns)",
      ylabel="Joint passes per 1,000 launches")
b.set_title("B    Hold all powers fixed",loc="left",weight="bold",pad=12)
b.legend(ncol=2,fontsize=9,loc="upper center",frameon=False,columnspacing=1.3)
b.plot(.5,0,"o",c=blue,ms=7)
fig.savefig(ROOT/"rays.png",dpi=180)
