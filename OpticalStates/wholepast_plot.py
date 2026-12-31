import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
C=read("wholepast-curve")
D=read("wholepast-laws")
fig,ax=plt.subplots(1,2,figsize=(10.5,4.4),layout="constrained")
ax[0].loglog([float(z["epsilon"]) for z in C],[float(z["fraction"]) for z in C],lw=2.6,c=blue)
ax[0].scatter([.01],[.07392996],c=orange,zorder=4)
ax[0].annotate("1% permits 7.39%",xy=(.01,.07392996),xytext=(.00023,.43),color=orange,arrowprops={"arrowstyle":"->","color":orange})
ax[0].set(title="How close to binary?",xlabel="Allowed one-step discrepancy",ylabel="Largest mean fractionality at half input")
ax[0].grid(alpha=.16)
keep=D[4:13]
bottom=[0.]*len(keep)
for key,lab,c in (("zero","Zero",blue),("half","Half",orange),("one","One",green)):
    y=[float(z[key]) for z in keep]
    ax[1].bar(range(9),y,bottom=bottom,label=lab,color=c)
    bottom=[a+b for a,b in zip(y,bottom)]
ax[1].set(title="A meter that attains the 1% bound",xticks=range(9),
          xticklabels=["−4","−3","−2","−1","0","1","2","3","4"],
          xlabel="Power of four in the early-to-late odds",ylabel="Probability of each reading",ylim=(0,1.16))
ax[1].legend(frameon=False,ncol=3,loc="upper center",fontsize=10)
fig.savefig(ROOT/"wholepast.png",dpi=175)
