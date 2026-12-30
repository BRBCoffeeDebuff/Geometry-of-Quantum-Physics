"""51O. Approach to the limiting error exponent."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4),layout="constrained")
rows=read("clockrate-data")
for ax,m in [(a,2),(b,7)]:
    for r,col in [(4,blue),(12,green),(48,orange)]:
        q=[x for x in rows if int(x["m"])==m and int(x["r"])==r]
        u=[float(z["R"]) for z in q]
        cap=float(q[0]["optimal_slope"])
        ax.loglog(u,[float(z["ratio"])/cap for z in q],"o-",color=col,label=f"Power {r}")
    ax.axhline(1,ls=":",lw=2,color=gray,label="Best limiting cost")
    ax.set(title=f"{m} possible times",xlabel="Log inverse background",ylabel="Cost per nat / limiting minimum",ylim=(.86,50))
    ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"clockrate.png",dpi=180)
