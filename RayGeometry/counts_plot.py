"""Where a one-bias guarantee stops being informative."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.8))
fig.subplots_adjust(left=.081,right=.973,top=.78,bottom=.17,wspace=.31)
fig.text(.045,.915,"Small absorption constrains the tested setting",fontsize=17,weight="bold")
a.set_title("Keep the force at 0.5",loc="left",fontsize=12,pad=14)
rows=[r for r in read("counts-cross") if int(r["k"])==44 and float(r["r"])==.5]
x=[float(s["eps"]) for s in rows]
for field,lab,c in [("bound","Proved upper limit",blue),("tv","Actual distribution error",green)]:
    a.loglog(x,[float(s[field]) for s in rows],".-",ms=8,lw=2,label=lab,color=c)
a.set(xlabel="Link to the second oscillator",ylabel="Largest error in any event probability",ylim=(1e-12,1.))
a.legend(loc="upper left",frameon=False,fontsize=10)
b.set_title("Now increase the force",loc="left",fontsize=12,pad=14)
rows=read("counts-scan")
x=np.linspace(.45,1.05,121)
b.plot(x,np.exp(-x*x),ls="--",lw=2,color=blue,label="Ordinary prediction")
for eps,c in [(.1,green),(.001,orange)]:
    subset=[r for r in rows if float(r["eps"])==eps]
    b.plot([float(r["r"]) for r in subset],[float(r["vac"]) for r in subset],color=c,lw=2.2,label=f"Link = {eps}")
b.set(xlim=(.45,1.05),ylim=(-.025,.85),xlabel="Force magnitude",ylabel="Vacuum probability")
b.legend(loc="upper right",frameon=False,fontsize=10)
for ax in (a,b): ax.grid(axis="y",alpha=.15)
fig.savefig(ROOT/"counts.png",dpi=180)
