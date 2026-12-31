"""50F. Two interleaved trines cover all orientations."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray,green
style(plt)
data=read("turncut-coverage")
def get(key):
    return np.array([float(v[key]) for v in data])
fig,ax=plt.subplots(1,2,figsize=(9.6,4),layout="constrained",gridspec_kw=dict(width_ratios=[.8,1.45]))
a,b=ax
for j,(c,t) in enumerate([(blue,0),(orange,np.pi/6)]):
    for x in np.arange(3)*2*np.pi/3+t:
        u,v=np.cos(x),np.sin(x)
        a.plot([-u,0],[-v,0],color=c,ls=":",lw=1.6)
        a.annotate("",(u,v),(0,0),arrowprops=dict(arrowstyle="-|>",lw=2,color=c,mutation_scale=14))
        a.scatter([-u],[-v],s=25,facecolors="white",edgecolors=c)
a.set_aspect("equal");a.set(xlim=(-1.15,1.15),ylim=(-1.15,1.15))
a.set_axis_off()
a.set_title("Two trines, 30° apart",weight="bold",fontsize=12)
for key,label,c in [("one","First trine",blue),("two","Second trine",orange),("capped","Combined after capping",green)]:
    b.plot(get("degrees"),get(key),lw=2,c=c,label=label)
b.axhline(get("floor")[0],c=gray,lw=1,ls=":")
b.set(xlim=(0,60),ylim=(-.004,.185),xlabel="Hidden phase in one sector (degrees)",ylabel="Minimum input weight")
b.set_title("The two weights never vanish together",fontsize=12,weight="bold")
b.legend(loc="upper center",frameon=False,fontsize=8,ncol=2)
fig.savefig(ROOT/"turncut.png",dpi=180)
