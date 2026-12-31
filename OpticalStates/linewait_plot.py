import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import read,ROOT,style,blue,green,orange,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.2,4.2),layout="constrained")
A=read("linewait-curve")
B=read("linewait-data")
x=[float(t["span"]) for t in A]
ax.plot(x,[float(t["upper"]) for t in A],c=green,lw=2.3,label="Upper bound for any network")
ax.plot(x,[float(t["two_path"]) for t in A],c=blue,lw=2.3,label="Two paths, fixed center time")
ax.set(xlim=(0,16),ylim=(0,1),xlabel="Delay span / pulse width",title="Why two paths fall short",ylabel="Matched single probability")
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.legend(frameon=False,fontsize=10,loc="center right")
x=[float(t["span"]) for t in B]
for col,c,ls,name in [("upper",green,"-","Lower limit on error"),("filter",blue,"-","Computed design"),("lower",orange,"--","Upper limit for this design")]:
    y=[1-float(t[col]) for t in B]
    bx.plot(x,y,c=c,ls=ls,lw=2,marker="o" if col=="filter" else None,ms=4,label=name)
bx.set(xscale="log",yscale="log",xlabel="Delay span / pulse width",title="More paths reduce the error",ylabel="Miss probability")
bx.set_xticks([3,6,12,24,48,96],labels=[3,6,12,24,48,96])
bx.set_yticks([.01,.03,.1,.3,1],labels=["1%","3%","10%","30%","100%"])
bx.legend(frameon=False,loc="lower left",fontsize=9)
fig.savefig(ROOT/"linewait.png",dpi=180)
