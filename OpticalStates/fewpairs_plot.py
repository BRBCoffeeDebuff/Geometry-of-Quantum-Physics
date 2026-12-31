import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import read,ROOT,style,blue,orange,green,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.2),layout="constrained")
a=read("fewpairs-data")
r=[t for t in a if t["name"]=="spectator"]
deg=[float(t["angle"]) for t in r]
for field,label,color in [("singles","One",blue),("doubles","Two",orange)]:
    ax.plot(deg,[float(t[field]) for t in r],label=label,color=color,lw=2.3)
ax.plot(deg,[1-float(t["singles"])-float(t["doubles"]) for t in r],label="Blank",color=gray,lw=2.3)
ax.legend(frameon=False,ncol=3,loc="upper center")
ax.set(xlabel="Rotation into a fourth channel (degrees)",ylabel="Trial probability",title="When a second move becomes possible",
       xlim=(0,90),ylim=(-.012,.8),xticks=[0,15,30,45,60,75,90])
ax.yaxis.set_major_formatter(PercentFormatter(1))
r=read("fewpairs-curve")
for k,c in [(1,blue),(2,orange),(3,green)]:
    bx.plot([float(t["s"]) for t in r],[float(t["bound"+str(k)]) for t in r],
            color=c,lw=2.2,label=str(k)+(" mode" if k==1 else " modes"))
limit=float(read("fewpairs-test")[0]["pair_floor"])
bx.plot([.85,.85,.4],[0,limit,limit],color=gray,ls=":",lw=1.3)
bx.scatter([.85],[limit],color=orange,s=31)
bx.annotate("Test point",(.85,limit),(.54,.097),arrowprops=dict(arrowstyle="->",color=gray))
bx.set(xlim=(.4,1.125),ylim=(-.006,.29),xlabel="Mean number after subtracting the coherent part",
       ylabel="Minimum ordered pairs per trial",title="A conservative first-harmonic bound")
bx.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"fewpairs.png",dpi=180)
