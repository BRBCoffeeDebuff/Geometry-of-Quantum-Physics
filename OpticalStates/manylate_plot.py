import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=[r for r in read("manylate-data") if r["case"]=="half"]
fig,ax=plt.subplots(figsize=(7.45,4.25),layout="constrained")
n=[1]+[int(r["reports"]) for r in D]
for k,c,l in [("posterior",orange,"Move to the updated probability"),("jumping",blue,"Wait and jump once")]:
    ax.plot(n,[0]+[float(r[k]) for r in D],lw=2.5,color=c,label=l)
ax.scatter(n[1:],[float(r["lp10"]) for r in D],s=29,edgecolor=green,facecolor="white",
           zorder=4,label="Minimum using adjacent pairs")
ax.set(title="Different paths give the same report probabilities",
       xlabel="Number of reports",ylabel="Mean cumulative amount moved",xticks=[1,2,3,4,6,8,10,12,14],
       ylim=(-.03,1.13))
ax.legend(loc="lower right",frameon=False,fontsize=10)
ax.grid(alpha=.17)
fig.savefig(ROOT/"manylate.png",dpi=165)
