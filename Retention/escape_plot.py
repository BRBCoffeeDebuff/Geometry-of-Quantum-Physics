"""Escape alarms can test a tolerance but fail to certify an exact energy."""
from common import ROOT,read,style,ink,orange,blue,green,gray
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.25,5.3))
fig.subplots_adjust(top=.74,left=.073,right=.962,bottom=.22,wspace=.36)
data={r["case"]:r for r in read("escape-data")}
x=np.linspace(0,1,1001)
a.fill_between(x,0,.04,color=blue,alpha=.10)
a.axhline(.04,color=gray,linestyle="--")
a.plot(x,.101*x,color=green,lw=2.5)
a.plot(x,.101*(1-x),color=blue,lw=2.5)
a.text(.285,.091,"Output 1",color=blue,weight="bold")
a.text(.79,.067,"Output 2",color=green,weight="bold",ha="center")
a.text(.5,.019,"Below the alarm",ha="center",color=gray)
a.set(ylim=(0,.113),xlim=(0,1),xticks=[0,.25,.5,.75,1],xticklabels=["0%","25%","50%","75%","100%"],
      xlabel="Share routed to output 2",ylabel="Energy in reference units",
      yticks=[0,.02,.04,.06,.08,.10])
a.set_title("If 0.101 escapes, one output must qualify",loc="left",weight="bold",size=11.5,pad=13)
names=("nominal","tiny")
t=np.arange(3)
for i,(n,c,label) in enumerate(zip(names,[blue,orange],["Full capture on success","1.5% lost on success"])):
    d=data[n]
    vals=[float(d["cost"]),float(d["target"]),float(d["exact"])]
    b.bar(t+(i-.5)*.34,vals,width=.33,color=c,label=label)
    for j,v in enumerate(vals):
        b.text(j+(i-.5)*.34,v+.028,f"{v:.3f}",ha="center",color=c,size=9.2,weight="bold")
b.set(ylim=(0,1.35),xticks=t,xticklabels=["Mean alarm\nand flag score","Marked pad\nkeeps ≥90%","Marked pad\nkeeps 100%"],
      yticks=[0,.25,.50,.75,1],ylabel="Score or probability per launch")
b.legend(frameon=False,loc="upper left",fontsize=9.4)
b.set_title("The same records can hide small losses",loc="left",weight="bold",size=11.5,pad=13)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.16)
fig.text(.042,.917,"What can one randomly chosen exit tell us?",weight="bold",size=16)
fig.text(.042,.833,"Watch either exit after isolation. Keep every launch, including silence and double reports.",color=gray)
fig.text(.042,.04,"The last two pairs of bars describe the simulated receivers. The experiment would record flags, the chosen exit and an alarm.",size=9.6,color=gray)
fig.savefig(ROOT/"escape.png",dpi=180)
