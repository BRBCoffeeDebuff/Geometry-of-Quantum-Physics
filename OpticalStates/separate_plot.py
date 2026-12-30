"""45S. Photon likelihood ordering and a sharp support segment."""
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import poisson
from common import style,read,ROOT,blue,green,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.45))
n=np.arange(12)
for mean,col,offset,name in [(3.8,blue,-.19,"Full power"),(1.9,orange,.19,"Half power")]:
    a.bar(n+offset,poisson.pmf(n,mean),width=.38,color=col,label=name)
a.legend(frameon=False)
a.set(xlabel="Number in one arm",ylabel="Probability",xticks=n,xlim=(-.65,10.7))
a.set_title("Two overlapping number distributions",loc="left",weight="bold",fontsize=12)
cells=read("separate-vertices")
x,y=np.array([(float(r["r"]),100*float(r["c"])) for r in cells]).T
b.scatter(x,y,color=gray,s=31,alpha=.8)
sel=[i for i,r in enumerate(cells) if float(r["slack"])<1.e-8]
xs,ys=x[sel],y[sel]
r=np.linspace(.67,.92)
b.plot(r,np.interp(r,xs,ys,left=np.nan,right=np.nan),color=green,lw=3)
b.plot(r,100*(r-.64799020439175)/.97677132667077,c=green,ls="--",lw=1.2)
b.scatter(xs,ys,s=42,c=green)
b.text(xs[0]-.046,ys[0]+.45,"1 and 4",fontsize=10)
b.text(xs[1]+.006,ys[1]-.55,"2 and 3",fontsize=10)
b.scatter([.8,.8],[15.5624752,0],color=[green,orange],edgecolors="white",s=75,zorder=5)
b.text(.806,12,"15.56%",color=green,fontsize=10)
b.text(.806,.2,"One photon",color=orange,fontsize=10)
b.set(xlabel="Average full-power rate",ylabel="Balanced doubles (%)",xlim=(.68,.91),ylim=(-1.7,34))
b.set_title("Mixing two pairs of thresholds",loc="left",weight="bold",fontsize=12)
for ax in (a,b):
    ax.grid(axis="y",alpha=.16)
fig.tight_layout(pad=1.1,w_pad=2)
fig.savefig(ROOT/"separate.png",dpi=180)
