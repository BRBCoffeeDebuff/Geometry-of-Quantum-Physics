import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import read,ROOT,style,blue,green,orange,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.3,4.2),layout="constrained")
D=[t for t in read("nearshape-data") if float(t["phase"])==0 and int(t["proved"])]
A=[t for t in read("nearshape-other") if float(t["free"])>=.96]
ax.plot([0,.04],[0,.12],lw=2,color=green,label="Proved ceiling")
for arr,c,mark,lab in [(D,blue,"o","First and third shapes"),(A,orange,"x","Complex mixtures")]:
    ax.scatter([1-float(t["free"]) for t in arr],[1-float(t["template"]) for t in arr],
        s=36,color=c,marker=mark,label=lab,zorder=4)
ax.set(title="A small preparation error limits shape error",xlabel="Free preparation error",ylabel="Error of the best matched pulse",
       xticks=np.arange(5)*.01,xlim=(-.0006,.041),ylim=(-.002,.125))
ax.legend(frameon=False,fontsize=9,loc="upper left")
ax.xaxis.set_major_formatter(PercentFormatter(1,0))
ax.yaxis.set_major_formatter(PercentFormatter(1,0))
B=read("nearshape-band")
for key,c,label in [("conditional",orange,"Overlap after selecting the band"),("mass3",blue,"Fraction of shape 3 retained")]:
    bx.plot([float(t["cutoff"]) for t in B],[float(t[key]) for t in B],color=c,lw=2.2,marker="o",ms=4,label=label)
bx.axhline(0,color=gray,ls=":",label="Overlap on the full line")
bx.set(title="Two orthogonal waves can look identical",xscale="log",
       xlabel=r"Upper frequency in the observed band, $\tau k$",ylim=(-.03,1.04))
bx.legend(frameon=True,framealpha=1,edgecolor="none",fontsize=9,loc="center left")
bx.yaxis.set_major_formatter(PercentFormatter(1,0))
fig.savefig(ROOT/"nearshape.png",dpi=180)
