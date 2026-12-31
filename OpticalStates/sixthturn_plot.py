import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,blue,orange,green,gray,style

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.4,4.1),layout="constrained")
ax=axes[0]
r=read("sixthturn-spins")[:19]
x=[int(a["degree"]) for a in r]
for key,label,color,marker in (("single","Unmixed highest frequency",orange,"."),("score","Mixed spin",blue,"o"),("clipped","Continuous turn",green,"")):
    ax.plot(x,[float(a[key]) for a in r],label=label,color=color,marker=marker,ms=4,lw=1.6)
ax.set(xlabel="Degree of two-path rotation",ylabel="Four times dark probability",title="Mixing prevents exact repeats",xticks=range(0,19,3))
ax.set_ylim(-.15,5.1)
ax.legend(frameon=False,fontsize=9,ncol=2,loc="upper left",columnspacing=.9,handlelength=1.3)
ax=axes[1]
r=read("sixthturn-pair")[:6]
x=[int(a["m"]) for a in r]
for key,label,color in (("ordinary","Single path mark",green),("opposite","Opposite pair, fixed turn",blue),("opposite_continuous","Opposite pair, continuous turn",orange)):
    ax.plot(x,[2*j*float(a[key]) for j,a in zip(x,r)],"o-",ms=4,color=color,label=label)
ax.set(title="A distinction even for three paths",xlabel="Number of paths",ylabel="Scaled dark probability",ylim=(.94,1.87),xticks=x)
ax.legend(frameon=False,fontsize=9,loc="center right",bbox_to_anchor=(1,.26))
fig.savefig(ROOT/"sixthturn.png",dpi=180)
