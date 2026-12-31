import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("faintport-data")
fig,ax=plt.subplots(1,2,figsize=(10.3,4.6),layout="constrained")
for i,(test,title) in enumerate([("edge","Two ports divide the wave"),("third","A third port takes half the remainder")]):
    for rule,c,lab,ls in [("half",green,"Amplitude",":"),("square",orange,"Fourth power","-"),("ordinary",blue,"Squared amplitude","--")]:
        rows=[r for r in D if r["test"]==test and r["rule"]==rule]
        ax[i].plot([float(r["p"]) for r in rows],[100*float(r["delta"]) for r in rows],
                   color=c,lw=2.4,label=lab,ls=ls)
    ax[i].set(xlabel="Initial share at the first port",title=title,xlim=(0,1),ylim=(-5,15))
    ax[i].grid(alpha=.15)
ax[0].legend(frameon=False,fontsize=10,loc="upper right")
ax[0].text(.5,2,"All three give zero change",ha="center",color=gray)
ax[1].scatter([1/3],[9.4827866],color=orange,zorder=4)
ax[1].annotate("+9.48 points at equal shares",xy=(1/3,9.4827866),xytext=(.43,12.5),
               ha="center",fontsize=10,color=orange,arrowprops=dict(arrowstyle="->",color=orange))
ax[0].set_ylabel("Change in second stretch rate\n(percentage points)")
fig.savefig(ROOT/"faintport.png",dpi=180)
