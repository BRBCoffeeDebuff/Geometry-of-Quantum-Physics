import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("weakcurrent-data") if r["attenuation"]=="1"]
fig,ax=plt.subplots(figsize=(7.5,4.55),layout="constrained")
n=[int(r["steps"]) for r in D]
for k,c,l in [("posterior",orange,"Physically track the posterior"),
              ("move_floor",blue,"Lower bound with random phase check"),
              ("jump",green,"Minimum for labels alone")]:
    ax.plot(n,[float(r[k]) for r in D],color=c,label=l,marker="o",lw=2,ms=4)
ax.set(xscale="log",yscale="log",title="Same duration and final quantum contrast",
       xlabel="Number of changes allowed",ylabel="Mean total movement in units of load")
ax.set_xticks([1,4,16,64,256,1024,4096],["1","4","16","64","256","1024","4096"])
ax.set_yticks([.5,1,2,4,8,16,32],["½","1","2","4","8","16","32"])
ax.grid(alpha=.15)
ax.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"weakcurrent.png",dpi=165)
