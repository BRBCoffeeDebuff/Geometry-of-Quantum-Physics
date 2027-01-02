import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,blue,orange,gray,green,style

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.5,4.1),layout="constrained")
ax=axes[0]
r=[a for a in read("rankread-data") if float(a["normal"])==.7]
x=[int(a["depth"]) for a in r]
ax.fill_between(x,[float(a["lower"]) for a in r],[float(a["upper"]) for a in r],color=blue,alpha=.22,label="Allowed by strict rankings")
ax.axhline(.7,c=blue,lw=2,label="Ordinary path rate")
ax.axhline(49/58,c=orange,ls="--",label="Normalized fourth power")
ax.set(xlabel="Largest block size per side",ylabel="First path probability",title="With a known fair reference",xscale="log",ylim=(0,1.01))
ax.set_xticks([1,2,4,8,16,32,64],labels=[1,2,4,8,16,32,64])
ax.legend(frameon=False,fontsize=9,loc="lower right")
ax=axes[1]
for i,(k,c) in enumerate((("ordinary",blue),("renormalized",orange))):
    a=next(r for r in read("rankread-readers") if r["model"]==k)
    ax.bar([i-.15,i+.15],[float(a["p2"]),float(a["reference"])],color=[c,gray],width=.28)
    for x,t in ((i-.15,"p2"),(i+.15,"reference")):
        y=float(a[t])
        ax.text(x,y+.012,f"{y:.3f}",ha="center",color=gray)
ax.set_xticks([0,1],labels=["Ordinary","Fourth power"])
ax.set(ylabel="Probability of all first labels",title="Two 70/30 trials versus one fair trial",ylim=(0,.86))
ax.text(.5,.93,"Color = two trials     Gray = reference",transform=ax.transAxes,ha="center",fontsize=10)
fig.savefig(ROOT/"rankread.png",dpi=180)
