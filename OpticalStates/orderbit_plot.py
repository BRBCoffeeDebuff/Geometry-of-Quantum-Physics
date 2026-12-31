"""Boundary returns repeat while interior ones contract."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
rows=read("orderbit-data")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.8,3.7),layout="constrained")
for key,c,label in [("edge",orange,"Phase only"),("quarter",blue,"Turn and mix")]:
    v=[r for r in rows if r["case"]==key and int(r["order"])<=14]
    ax.plot([int(r["order"]) for r in v],[100*float(r["probability"]) for r in v],
            c=c,lw=1.6,marker="o",label=label)
ax.set(title="A quarter turn with a bypass",ylabel="Bright output (%)",xlabel="Order in the occupied path",ylim=(-6,110),xticks=range(0,15,2))
ax.legend(frameon=False,fontsize=9,loc="lower right")
v=[r for r in rows if r["case"]=="quarter" and int(r["order"])<=14]
x=[int(r["order"]) for r in v]
bx.bar(x,[100*float(r["probability"]) for r in v],color=[green if k==2 else blue for k in x])
bx.axhline(100*float(v[6]["probability"]),ls=":",lw=2,color=orange,label="Best alternative, order six")
bx.set(title="One setting separates order two",xlabel="Order in the occupied path",ylabel="Bright output (%)",ylim=(0,90),xticks=range(0,15,2))
bx.legend(loc="lower right",frameon=True,fontsize=9)
fig.savefig(ROOT/"orderbit.png",dpi=180)
