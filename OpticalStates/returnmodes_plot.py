import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,gray
style(plt)
D=read("returnmodes-data")
fig,ax=plt.subplots(1,2,figsize=(10.3,4.35),layout="constrained")
for tag,c,label in (("ideal",blue,"Tetrahedron"),("routing",orange,"Hidden pairs")):
    a = next(r for r in D if r["kind"]==tag)
    off = -.165 if tag=="ideal" else .165
    ax[0].bar([i+off for i in range(3)],[float(a["overlap"]),float(a["once"]),float(a["score"])],width=.31,color=c,label=label)
ax[0].set(xticks=[0,1,2],xticklabels=["Normalized\noverlap","Sum of three\nreturns","Two-round\nscore"],ylim=(0,1.32),title="Same first checks, different return")
ax[0].legend(frameon=False,loc="upper center",ncol=2,fontsize=10)
for tag,c,label in (("bounded",blue,"Half-power cap"),("general",orange,"Power conservation alone")):
    rows=[r for r in D if r["kind"]==tag]
    ax[1].plot([float(r["low"]) for r in rows],[float(r["score"]) for r in rows],color=c,lw=2.5,label=label)
ax[1].set(xlabel="Total on the two dimmest meters",title="Smallest score a wave needs",ylabel="Two-round score",xlim=(0,.43),ylim=(-.02,.71))
ax[1].legend(frameon=False,fontsize=10)
ax[1].grid(alpha=.15)
fig.savefig(ROOT/"returnmodes.png",dpi=175)
