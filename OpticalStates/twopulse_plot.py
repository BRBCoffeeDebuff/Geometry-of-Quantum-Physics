import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.7,4.1),layout="constrained")
r=read("twopulse-data")
ax=axes[0]
ax.bar([int(t["width"]) for t in r],[100*float(t["coincidence"]) for t in r],color=blue)
ax.set(xticks=range(1,10),title="Independent copies with this spectrum",xlabel="Available consecutive drive levels",ylabel="Smallest coincidence rate (%)")
ax.text(9,.1,"0",ha="center",color=blue)
ax=axes[1]
r=read("twopulse-reuse")
for j,(label,col) in enumerate([("Fresh drives",orange),("Shared drive",green)]):
    ax.bar(j,100*float(r[j]["coincidence"]),color=col,width=.56)
    ax.text(j,100*float(r[j]["coincidence"])+.15,f'{float(r[j]["coincidence"]):.2%}',ha="center")
ax.set_xticks([0,1],["Fresh drives","Shared drive"])
ax.set(ylim=(0,6),title="Identical single-pulse states in both tests",xlabel="Each drive starts at a definite energy",ylabel="Coincidence rate (%)")
fig.savefig(ROOT/"twopulse.png",dpi=180)
