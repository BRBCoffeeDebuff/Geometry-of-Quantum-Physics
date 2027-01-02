"""50M. One phase is enough to fail a matrix-positivity test."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(9.2,4.15),layout="constrained")
data=read("statecut-data")
for i,r in enumerate(data):
    x=float(r["value"])
    a.barh(i,x,color=[blue,orange][i],height=.46)
    a.text(x+.04,i,f"{x:.4f}",color="white",weight="bold",va="center")
a.axvspan(0,.47,color=blue,alpha=.09)
a.axvline(0,color=gray,ls=":")
a.text(.23,.5,"Quantum\nrange",ha="center",va="center",fontsize=9)
a.set(xlim=(-1.1,.47),yticks=[0,1],yticklabels=["Right angle","Maximum"],xlabel="Four-setting score",ylim=(-.55,1.55))
a.set_title("One input already fails",fontsize=12,weight="bold")
res=read("statecut-power")[4:]
b.plot([int(q["label"].split("_")[1])/1.e4 for q in res],[float(q["reject"]) for q in res],c=blue,marker=".",lw=2)
b.axhline(.9,c=gray,ls=":")
b.set(xlim=(0,.6),ylim=(0,1.04),xlabel="Independent missing records (%)",ylabel="Rejection probability")
b.set_title("Right-angle example, 250,000 trials",fontsize=12,weight="bold")
fig.savefig(ROOT/"statecut.png",dpi=180)
