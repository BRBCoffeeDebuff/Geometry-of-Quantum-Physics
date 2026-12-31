"""39S. Decision ranges and the two field contributions."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.6))
fig.subplots_adjust(top=.727,bottom=.226,left=.077,right=.961,wspace=.31)
fig.text(.035,.91,"A better reply with a less precise meter",fontsize=19,weight="bold")
fig.text(.035,.835,"The same five bits can do more with different thresholds. Sending more light also reduces the energy the meter must put into the line.",color=gray)
rows=read("replycost-check")
for name,c,label in [("old",orange,"Original table"),("new",blue,"Revised table")]:
    data=[r for r in rows if r["choice"]==name]
    a.plot([float(r["S"]) for r in data],[float(r["max_risk"])*1000 for r in data],
           color=c,label=label,lw=2,marker="o",ms=4)
a.axhline(.1/.0046638,color=gray,ls="--",lw=1.1)
a.text(10.71,21.463,"Necessary ceiling",fontsize=9,color=gray)
a.set(xlabel="Effective strength  S",ylabel="Worst sampled squared error  (× 1,000)",xticks=[10.60,10.65,10.70,10.75,10.80],ylim=(21.16,21.635))
a.legend(loc="lower left",frameon=False,fontsize=10)
a.set_title("Estimating signed amplitude",pad=12,weight="bold",fontsize=12)
r=read("replycost-data")[2:]
for row in r:
    x=int(row["signals"])
    lo,hi=[float(row[k]) for k in ["total_normal_min","total_sufficient"]]
    c=green if x==18 else blue
    b.vlines(x,lo,hi,color=c,lw=5)
    b.plot([x,x],[lo,hi],ls="",color=c,marker="_",ms=14,mew=1.6)
    b.text(x,hi+.28,f"{lo:.2f} – {hi:.2f}",ha="center",color=c,weight="bold",fontsize=10)
b.set(xlabel="Number of full-strength preparations",ylabel="Signal plus meter energy  (ℏ / τ)",
      xlim=(16.45,20.55),ylim=(91.3,97.8),xticks=range(17,21))
b.text(17,96.7,"15 or 16 cost over 100",color=gray,fontsize=10)
b.set_title("Certified ranges for a Gaussian reading",pad=12,weight="bold",fontsize=12)
fig.text(.035,.052,"Only the field energies are priced. The best count for a more general measurement is still open between 17 and 18. No laboratory data.",color=gray,fontsize=10)
fig.savefig(ROOT/"replycost.png",dpi=180)
