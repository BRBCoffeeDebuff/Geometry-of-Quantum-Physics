"""How a finite shared list makes a continuous nonlinear dial response."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,orange,green,blue,gray
from switches import KNOT
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.2,4.65),layout="constrained",width_ratios=[1,1.12,1.08])
t=np.linspace(0,2*np.pi,361)
a.plot(np.cos(t),np.sin(t),lw=1,color=gray)
a.scatter(np.cos(KNOT),np.sin(KNOT),color=blue,zorder=3,s=32)
beta=KNOT[1]
p=np.linspace(-beta,beta,101)
R=.4+.6*np.sin(beta-np.abs(p))/np.sin(beta)
a.fill(np.r_[0,R*np.cos(p),0],np.r_[0,R*np.sin(p),0],color=orange,alpha=.26)
a.annotate("",xy=(1,0),xytext=(0,0),arrowprops=dict(arrowstyle="->",color=orange,lw=2.2))
a.text(1.055,-.04,"0",fontsize=10,color=gray)
a.set_aspect("equal")
a.set_axis_off()
a.set_title("Twelve possible instructions",fontsize=12,weight="bold")
a.text(0,-1.25,"Private angle inside a local arc",ha="center",fontsize=10)
r=read("switches-response")
for label,k,col in [("One projected arrow","arrow",orange),("Random switching angle","local",blue)]:
    b.plot([float(x["angle"])*180/np.pi for x in r],[float(x[k]) for x in r],color=col,lw=2.3,label=label)
b.set(xlabel="Analyzer angle (degrees)",ylabel="Mean sign for instruction zero",xticks=[-180,-90,0,90,180],ylim=(-1.1,1.6))
b.legend(frameon=False,loc="upper center",fontsize=9)
b.set_title("A different local response",fontsize=12,weight="bold")
q=np.linspace(.85,1,301)
g=.9**3*(q*(10/9+5/48)-10/9)/(22/9)
c.axvspan(32/35,.98,color=green,alpha=.12)
c.axhline(0,color=gray,ls="--",lw=1.2)
c.plot(q,g,color=blue,lw=2.2)
c.scatter([.98],[float(read("switches-test")[0]["local"])-13/22],color=green,zorder=5)
c.text(.945,-.018,"Known local fit\nabove arrow limit",color=green,ha="center",fontsize=9)
c.set(xticks=[.85,32/35,.95,.98,1],xticklabels=[".85",".914",".95",".98","1"],xlabel="Fraction of target state retained",ylabel="Excess over the arrow score",ylim=(-.027,.036))
c.set_title("Where both results hold",fontsize=12,weight="bold")
fig.savefig(ROOT/"switches.png",dpi=180)
