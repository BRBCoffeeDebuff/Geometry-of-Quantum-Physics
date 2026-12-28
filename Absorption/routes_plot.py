"""All four destinations and the consequence for the first visible mark."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,ink,gray,blue,orange,green
from routes import two

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,5.05),gridspec_kw={"width_ratios":[1.25,1]})
fig.subplots_adjust(left=.085,right=.96,top=.72,bottom=.18,wspace=.34)
x = np.linspace(0,1,601)
for k,c,ls in (("AA",gray,"--"),("BB",green,"--"),("AB",blue,"-"),("BA",orange,"-")):
    a.plot(x,[two(.55,q,.25)[k] for q in x],lw=2.35,c=c,ls=ls,label=k)
for q,s,c in ((.1,"AB",blue),(.9,"BA",orange)):
    a.axvline(q,ls=":",color=gray,alpha=.6)
    a.scatter([q],[two(.55,q,.25)[s]],c=c,ec="white",s=92,zorder=5)
a.set(xlabel="Later share sent toward A",ylabel="Transport cost",xlim=(0,1),ylim=(0,1.7))
a.legend(loc="upper center",ncol=4,frameon=False,columnspacing=.95,handlelength=1.6)
a.set_title("Lowest curve chooses the two marks",loc="left",pad=12,fontsize=12)
q0,q1=.55,14/15
for l,r,y,c in ((0,q0,1,blue),(q0,q1,0,orange),(q1,1,1,blue)):
    b.plot([l,r],[y,y],color=c,lw=3)
for q in (q0,q1):
    b.plot([q,q],[0,1],ls=":",c=gray,alpha=.6)
    b.scatter([q,q],[0,1],s=38,fc="white",ec=gray,zorder=5)
b.scatter([.1,.9],[1,0],color=[blue,orange],ec="white",s=92,zorder=6)
b.axhline(.55,ls="--",c=green,lw=2.2)
b.text(.035,.59,"Ordinary photon prediction",color=green,fontsize=10)
b.text(.095,.87,"A wins first",color=blue,weight="bold",fontsize=10)
b.text(.595,.09,"B wins first",color=orange,weight="bold",fontsize=10)
b.set(xlim=(0,1),ylim=(-.07,1.09),yticks=[0,.25,.55,.75,1],
      ylabel="Probability A wins first",xlabel="Later share sent toward A")
b.set_title("Prediction for the earlier mark",loc="left",pad=12,fontsize=12)
for ax in a,b:
    ax.grid(axis="y",alpha=.16)
fig.text(.05,.92,"The shortest transport changes an earlier answer",size=17,weight="bold")
fig.text(.05,.84,"First split fixed at 55/45. Dots mark the two later settings. Open circles leave ties unresolved.",c=gray)
fig.savefig(ROOT/"routes.png",dpi=180)
