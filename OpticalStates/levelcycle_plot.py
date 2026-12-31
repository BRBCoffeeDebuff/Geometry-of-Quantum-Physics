import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from common import read,ROOT,style,orange,blue,green,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.3),layout="constrained",gridspec_kw={"width_ratios":[1.3,1]})
flow=read("levelcycle-flows")
for k,t in enumerate(flow):
    a.scatter(k,0,s=555,color=ink,zorder=5)
    a.text(k,0,str(k),ha="center",va="center",color="white",zorder=6)
    for key,j,c,y in [("vacuum",k+2,blue,.86),("photon",k-1,orange,-.65)]:
        w=round(18*float(t[key]))
        if not w:continue
        a.add_patch(FancyArrowPatch((k,0),(j,0),arrowstyle="-|>",mutation_scale=12,
                connectionstyle="arc3,rad=-.55",lw=1.35*w,color=c,shrinkA=18,shrinkB=18))
        a.text((k+j)/2,y,str(w),ha="center",color=c,weight="bold")
a.text(3,1.23,"Vacuum moves the reserve up two",ha="center",color=blue)
a.text(3,-1.04,"One photon moves it down one",ha="center",color=orange)
a.axis("off")
a.set(xlim=(-.55,6.55),ylim=(-1.4,1.6),title="The source gets two fresh ticks")
q=read("levelcycle-data")
b.plot([float(t["phase"]) for t in q],[float(t["target"]) for t in q],"o-",color=blue)
b.axhline(5/9,ls="--",color=gray,label="Randomized phase")
b.set(ylim=(0,1.08),xticks=[0,1.5708,3.14159,4.71239,6.2832],xticklabels=["0","π/2","π","3π/2","2π"],xlabel="Phase applied to the photon",ylabel="Joint return probability",title="The energy counts miss a phase")
b.legend(frameon=False,loc="lower right",fontsize=9)
fig.savefig(ROOT/"levelcycle.png",dpi=180)
