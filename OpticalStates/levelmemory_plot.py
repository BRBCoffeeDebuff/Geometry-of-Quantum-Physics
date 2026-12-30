import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,green,gray,orange,ROOT,read
style(plt)
q=read("levelmemory-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.5),layout="constrained")
for ax,name,title,limit in [(a,"one","One tick",.5),(b,"flat","Two ticks",.75)]:
    pts=[v for v in q if v["law"]==name and v["broken"]=="0" and abs(float(v["M"])-.5)<1.e-8]
    ax.axhline(float(pts[0]["charge_cap"]),color=green,ls="--",label="Long memory limit")
    ax.axhline(limit,color=orange,ls=":",lw=2,label="Simple ladder ceiling" if name=="one" else "Any simple ladder ceiling")
    ax.plot([int(t["labels"]) for t in pts],[float(t["F"]) for t in pts],"o-",color=blue,label="Local construction")
    ax.set(xscale="log",xlabel="Paired reserve labels",ylabel="Joint return probability",title=title+", half diverted")
    ax.set_ylim([.34,.68] if name=="one" else [.45,.84])
    ax.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"levelmemory.png",dpi=180)
