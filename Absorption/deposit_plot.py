"""Two independent readings from the 30A runs."""
from common import ROOT,read,style,ink,blue,orange,green,gray
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.5),gridspec_kw={"width_ratios":[1.35,1]})
for kind,c,m,title in [("all",blue,"o","Errors allowed"),("exact",green,"s","No wrong reports")]:
    g=[t for t in read("deposit-data") if t["N"]=="3" and t["E"]=="5" and t["criterion"]==kind]
    a.plot([float(t["Q"]) for t in g],[float(t["correct"]) for t in g],
           color=c,marker=m,lw=2,label=title)
a.set(xticks=range(2,10),ylim=(-.03,1.03),xlabel="Energy of one accepted deposit (gap units)",
      ylabel="Best correct reports per launch")
a.legend(frameon=False,fontsize=10,loc="lower center")
a.set_title("Four reference levels",loc="left",fontweight="bold",pad=12)
for q,c in zip([5,6],(green,orange)):
    t=next(t for t in read("deposit-control") if t["case"]=="aligned" and t["Q"]==str(q))
    vals=np.array([float(t[k]) for k in ("meter","returned_energy","clock_change")])
    x=np.arange(3)+.18*(2*q-11)
    bars=b.bar(x,vals,.32,color=c,label=f"Deposit {q}")
    b.bar_label(bars,labels=[f"{v:g}" for v in vals],padding=3,fontsize=9)
b.axhline(0,color=gray,lw=1)
b.set(xticks=range(3),xticklabels=("Detector","Signal left","Clock gain"),ylim=(-.98,5.1),
      ylabel="Mean energy per launch (gap units)")
b.set_title("Same 75% error-free score",loc="left",fontweight="bold",pad=12)
b.legend(frameon=False,fontsize=10)
fig.subplots_adjust(wspace=.28,left=.075,bottom=.17,top=.86,right=.98)
fig.savefig(ROOT/"deposit.png",dpi=180)
