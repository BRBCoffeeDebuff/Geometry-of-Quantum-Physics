"""41A. Open-line cost, optional clock scale and strict shutoff."""
import numpy as np
from matplotlib.ticker import PercentFormatter
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray,ink
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4.1))
t=np.linspace(-3.,3.,1801)
a.plot(t,2/(1+t*t),color=blue,lw=2.25,label="Full turn")
a.plot(t,np.where(abs(t)<=1,4/(1+t*t),0),color=orange,lw=2.25,label="Finite drive")
a.set(xlabel="Time / pulse width",ylabel="Phase speed × pulse width",title="One charge moved in either case",
      xlim=(-3,3),ylim=(-.12,4.3))
a.legend(frameon=False,fontsize=10)
rows=read("onepole-curve")
def col(k):
    return np.array([float(r[k]) for r in rows])
b.plot(col("b"),col("cost"),lw=2.4,color=green)
b.axhline(1,color=gray,ls="--")
b.scatter([.5,1],[1.10792710185,1],color=[orange,blue],s=47,zorder=3)
b.set(xlabel="Fraction of the circle driven",xticks=[.25,.5,.75,1],title="Stretching the harmonic sheet",ylabel="Dimensionless cost",ylim=(.985,1.16))
b.annotate("1.108",xy=(.5,1.108),xytext=(.34,1.06),arrowprops={"arrowstyle":"->","color":ink})
c.fill_between(col('b'),col('lower'),col('upper')+col('tolerance'),color=green,alpha=.28,label="Proved interval")
rows2=read("onepole-count")
dots=[r for r in rows2 if r["depth"]=="512" and float(r["b"])>=.25]
c.scatter([float(r['b']) for r in dots],[float(r["block_probability"]) for r in dots],s=26,
          color=ink,label="512 modes per side")
c.set(xlabel="Fraction of the circle driven",xticks=[.25,.5,.75,1],title="Extra excitations",ylabel="Probability per trial",ylim=(-.004,.165))
c.yaxis.set_major_formatter(PercentFormatter(1,0))
c.legend(loc='lower left',fontsize=9,frameon=False)
fig.tight_layout(w_pad=1.7)
fig.savefig(ROOT/"onepole.png",dpi=180)
