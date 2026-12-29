import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import read,ROOT,style,blue,green,orange,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.2),layout="constrained")
rows=read("burst-curve")
for r,col in [(1,blue),(2,orange),(3,green)]:
    dat=sorted((float(t["p"]),1.e6*float(t["multiple"])) for t in rows
               if t["h"]=="1" and int(t["r"])==r and float(t["multiple"])>0)
    ax.plot(*zip(*dat),lw=2.1,label=str(r)+(" mode" if r==1 else " modes"),color=col)
ax.set(xlim=(.81,1.),ylim=(.01,100),yscale="log",xlabel="Assumed minimum single rate",
       ylabel="Required multiples per million trials",title="No energy cutoff or phase reference")
ax.xaxis.set_major_formatter(PercentFormatter(1))
ax.scatter([.9],[float(read("burst-test")[0]["multiple"])*1.e6],color=orange,zorder=3)
ax.legend(frameon=False,loc="lower right",fontsize=10)
a=read("burst-broken")[1:]
x=[int(t["K"]) for t in a]
bx.plot(x,[float(t["ratio"]) for t in a],"-o",lw=2,color=orange,label="Rare bursts in a count model")
bx.plot(x,[float(t["limit"]) for t in a],color=blue,lw=2,label="Free-stream ceiling")
bx.set(xscale="log",yscale="log",xlabel="Quanta in a rare burst",ylabel="Third factorial moment / second",
       title="A distribution the mixer cannot make")
bx.legend(frameon=False,loc="upper left",fontsize=10)
fig.savefig(ROOT/"burst.png",dpi=180)
