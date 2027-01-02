import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,gray,green
style(plt)
D=read("fairplane-data")
fig,ax=plt.subplots(1,2,figsize=(10.4,4.5),layout="constrained")
for name,mode,c,lab in (("tetra","fair",blue,"Visit all four"),("tetra","skip",orange,"Visit one only")):
    rows=[r for r in D if r["plane"]==name and r["rule"]==mode]
    t=[int(r["round"]) for r in rows]
    ax[0].semilogy(t,[float(r["spill"]) for r in rows],c=c,lw=2.3,label=lab)
    if mode=="fair":
        ax[0].semilogy(t,[float(r["certificate"]) for r in rows],c=gray,ls="--",label="Proved upper bound")
ax[0].set(xlabel="Rounds",ylabel="Mean action outside the top pair",title="How close to whole readings?",xticks=range(0,17,4))
ax[0].legend(frameon=False,fontsize=9)
T=[r for r in read("fairplane-records") if r["plane"]=="tilted"]
for i,(key,c,lab) in enumerate([("start",gray,"Squared area"),("rounded",blue,"Local feedback"),("rounded",orange,"Fair coin")]):
    X=T[:6] if i<2 else T[6:]
    ax[1].bar([j+.26*(i-1) for j in range(6)],[float(r[key]) for r in X],width=.245,label=lab,color=c)
ax[1].set(xticks=range(6),xticklabels=[r["subset"] for r in T[:6]],title="An asymmetric plane after 16 rounds",ylabel="Probability or observed fraction",xlabel="Two largest readings")
ax[1].legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"fairplane.png",dpi=175)
