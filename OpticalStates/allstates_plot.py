import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
import numpy as np
style(plt)
q=read("allstates-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12.,4.5),layout="constrained")
t=q[-2]
x=[float(t[k]) for k in ("initial","average_word","max_word","uniform")]
a.bar(range(4),x,color=[green,green,orange,blue],width=.62)
a.axhline(1,color=gray,lw=1,ls="--")
for i,f in enumerate(x):
    a.text(i,f+.068,f"{f:.3f}",ha="center",fontsize=10)
a.set(xticks=range(4),xticklabels=["Initial","Word\naverage","Largest\nword","All states"],ylabel="Mean absolute rotation rate",title="A meter with one hidden direction removed",ylim=(0,1.4))
for i in range(4):
    subset=[r for r in q if r["case"]=="signed_"+str(55540+i)]
    b.scatter([float(r["word_error"]) for r in subset],[float(r["wrong_count"]) for r in subset],s=15,color=blue,alpha=.6,label="Within the limit" if i==0 else None)
b.scatter(float(t["word_error"]),float(t["wrong_count"]),color=orange,marker="D",label="Hidden direction removed")
b.set(xscale="symlog",yscale="symlog",xlabel="Phase pattern error",ylabel="Probability of other than one mark",title="Testing signed interacting controls")
b.set_xscale("symlog",linthresh=1.e-9)
b.set_yscale("symlog",linthresh=1.e-9)
b.legend(frameon=False,fontsize=9,loc="upper center",bbox_to_anchor=(.5,-.15),ncol=2)
fig.savefig(ROOT/"allstates.png",dpi=180)
