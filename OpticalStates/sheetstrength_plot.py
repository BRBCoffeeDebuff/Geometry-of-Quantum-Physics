import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,blue,green,orange,style
style(plt)
r=read("sheetstrength-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.1),layout="constrained")
for ell,c,name in [(0,blue,"Common strength"),(.3,orange,"Derivative added")]:
    u=[q for q in r if q["case"]=="gate" and float(q["step"])==ell]
    for ax,key in [(a,"value"),(b,"second")]:
        ax.semilogx([float(q["size"]) for q in u],[float(q[key]) for q in u],
                    color=c,label=name,lw=2.2,marker="o",ms=3)
for ax,title in [(a,"A sharp gate exposes the difference"),(b,"A smooth ramp can stay finite")]:
    ax.set(title=title,xlabel="Largest retained harmonic",ylabel="Variance of gate reading",ylim=(2.35,4.55))
    ax.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"sheetstrength.png",dpi=180)
