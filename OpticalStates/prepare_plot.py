"""Acceptance, latent versus readout overlap and herald contamination."""
import matplotlib.pyplot as plt
from common import ROOT, read, style, blue, green, orange, gray
style(plt)
fig,ax=plt.subplots(1,3,figsize=(13,4.85))
fig.subplots_adjust(left=.063,right=.979,bottom=.227,top=.71,wspace=.39)
fig.text(.033,.915,"Precise preparation can be extremely rare",weight="bold",fontsize=19)
fig.text(.033,.823,"Equal superposition of vacuum and one excitation, relative phase +90°    /    half transmission    /    36W",fontsize=11,color=gray)
rows=[r for r in read("prepare-data") if float(r["a"])==.5 and int(r["sign"])==1]
def subset(lam,dark=0):
    return [r for r in rows if float(r["lam"])==lam and float(r["dark"])==dark]
def draw(a,group,key,col,name):
    a.plot([float(r["gain"]) for r in group],[float(r[key]) for r in group],
           color=col,lw=2,marker='o',ms=4,label=name)
a=ax[0]
draw(a,subset(.01),"pre_loss_overlap",blue,"Before loss")
draw(a,subset(.01),"measured_overlap",orange,"After loss")
a.set(xscale="log",xlabel="Comparison gain",ylabel="Target weight",ylim=(.39,1.05))
a.set_title("A   Two kinds of accuracy",loc="left",pad=11,weight="bold")
a.legend(frameon=False,fontsize=10,loc="lower right")
a=ax[1]
for l,c in [(.1,blue),(.01,green),(.001,orange)]:
    draw(a,subset(l),"success",c,f"λ = {l}")
a.set(xscale="log",yscale="log",xlabel="Comparison gain",ylabel="Accepted fraction",ylim=(1e-12,.02))
a.set_title("B   Cost per launch",loc="left",pad=11,weight="bold")
a.legend(frameon=False,fontsize=9,loc="lower left")
a=ax[2]
draw(a,subset(.001),"pre_loss_overlap",blue,"No dark clicks")
draw(a,subset(.001,.001),"pre_loss_overlap",orange,"0.1% dark clicks")
a.set(xscale="log",xlabel="Comparison gain",ylabel="Target weight before loss",ylim=(.39,1.05))
a.set_title("C   A false herald",loc="left",pad=11,weight="bold")
a.legend(frameon=False,fontsize=9,loc="lower right")
for a in ax:
    a.set_xticks([2,4,8,16,32,64,128],["2","4","8","16","32","64","128"])
    a.minorticks_off()
fig.text(.032,.047,"A uses auxiliary pair parameter λ = 0.01. B shows the price of weaker pairs. C uses λ = 0.001 with background in the herald detector alone.",color=gray,fontsize=10)
fig.savefig(ROOT/"prepare.png",dpi=180)
