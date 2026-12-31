"""49X. Keeping the signs on incomplete launches changes compatibility."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,gray
style(plt)
fig,ax=plt.subplots(figsize=(9.4,4.4),layout="constrained")
r=read("partialsigns-data")[60:]
x=[float(a["eff"]) for a in r]
for k,c,label in [("complete",blue,"Blank if any registration is missing"),("all",orange,"Keep each available sign")]:
    y=[float(a[k+"_low"]) for a in r]
    top=[float(a[k+"_high"]) for a in r]
    ax.fill_between(x,y,top,color=c)
    ax.plot(x,y,color=c,lw=2.5,label=label)
ax.plot([.9,.9],[.923212,1],color=gray,ls="--")
ax.scatter([.9,.9],[1,.923212],color=[blue,orange],zorder=5)
ax.set(xlabel="Registration probability per reader",ylabel="Highest compatible visibility",xlim=(.6,1),ylim=(.89,1.007))
ax.set_title("The classical record can fail even when complete triples alone allow it",fontsize=12,weight="bold")
ax.legend(frameon=False,loc="lower left")
fig.savefig(ROOT/"partialsigns.png",dpi=180)
