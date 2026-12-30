"""46A. Same flag, unequal return probabilities."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray,ink
from keepwave import span
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.7))
rows=[z for z in read("keepwave-data") if z["t"]=="1" and z["eta"]=="1"]
x=np.arange(3)
for j,(k,c,t) in enumerate([("ideal",blue,"Group only"),("parity",orange,"Parity marked"),("resolved",green,"Number marked")]):
    a.bar(x+.25*(j-1),[float(r[k]) for r in rows],width=.22,color=c,label=t)
a.axhline(1-np.exp(-1),ls="--",color=gray)
a.text(-.36,.647,"Same occupied rate for all three",color=gray,fontsize=10)
a.set_xticks(x,["Same","Quarter turn","Opposite"])
a.set(ylim=(0,.72),xlabel="Phase of the verification wave",ylabel="Flag and match per launch")
a.legend(loc="upper right",bbox_to_anchor=(1,.85),frameon=False,fontsize=9.6)
a.set_title("A hidden record changes the returning wave",fontsize=11.4,loc="left",weight="bold")
u=np.linspace(.35,1,501)
r=np.exp(-2)
lo,hi=np.array([span(j,r) for j in u]).T
q=1-np.exp(-1)
b.fill_between(u,lo*q*q,hi*q*q,alpha=.18,color=blue)
b.plot(u,hi*q*q,c=blue)
b.plot(u,lo*q*q,c=blue)
for k,c in [("ideal",blue),("parity",orange),("resolved",green)]:
    b.scatter(float(rows[0][k])/q**2,float(rows[2][k]),s=54,zorder=8,c=c)
b.annotate("Undisturbed",xy=(.993,.054),xytext=(.755,.018),color=ink,
           arrowprops=dict(arrowstyle="->",color=gray),fontsize=10)
b.text(.55,.11,"Allowed returns",color=blue,fontsize=10)
b.set(xlabel="Same-phase return / its maximum",ylabel="Opposite return per launch",
      xlim=(.35,1.035),ylim=(0,.41))
b.set_title("A perfect return fixes the other settings",fontsize=11.4,loc="left",weight="bold")
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.15)
fig.tight_layout(pad=1.35,w_pad=2.)
fig.savefig(ROOT/"keepwave.png",dpi=180)
