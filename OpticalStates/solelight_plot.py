import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.3),layout="constrained")
r=read("solelight-random")
x=[float(q["vacuum"]) for q in r if q["d"]=="2" and q["modes"]=="2"]
y=[float(q["direct"]) for q in r if q["d"]=="2" and q["modes"]=="2"]
a.scatter(x,y,s=15,alpha=.65,color=gray,label="Random two-mode encoders")
r=[v for v in read("solelight-data") if v["d"]=="2"]
a.plot([float(q["vacuum"]) for q in r],[float(q["fidelity"]) for q in r],color=blue,lw=2.4,label="Best with sharp source energy")
a.axhline(.5,color=orange,ls="--",label="One optical mode")
a.set(xlim=(-.015,.515),ylim=(.46,1.04),title="What silence costs a transmitted qubit",xlabel="Vacuum probability",ylabel="Recovered Bell overlap")
a.legend(frameon=False,fontsize=9,loc="lower left",bbox_to_anchor=(0,.11))
q=read("solelight-coherence")
b.plot([int(z["levels"]) for z in q],[float(z["F"]) for z in q],marker="o",color=green,lw=2.4)
b.axhline(.5,color=orange,ls="--",label="Sharp source prediction")
b.set(xscale="log",xticks=[1,2,4,8,16,32],xticklabels=["1","2","4","8","16","32"],xlabel="Coherently occupied battery levels",ylabel="Recovered Bell overlap",title="Changing the source at 50% vacuum",ylim=(.46,1.04))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"solelight.png",dpi=180)
