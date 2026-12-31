"""Information withheld by coarse-graining and finite-probe sampling."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.35,5.24),gridspec_kw=dict(width_ratios=[1.,1.]))
fig.subplots_adjust(left=.072,right=.965,top=.71,bottom=.18,wspace=.30)
fig.text(.043,.91,"A sign loses the distinction. A short histogram keeps it.",weight="bold",size=16.3)
fig.text(.043,.82,"The quantum upper bound allows nonlinear, non-Gaussian receivers. A conservative sampling guarantee is expensive.",color=gray)
col=lambda r,k:np.array([float(t[k]) for t in r])
d=read("bins-data")
r=[s for s in d if s["order"]=="8"]
x=np.arange(3)
a.scatter(x,col(r,"signal"),s=130,c=[gray,green,blue],zorder=3)
a.axhline(float(r[-1]["finite_ceiling"]),ls="--",lw=1.5,color=orange)
a.text(-.37,1.806,"Quantum ceiling",color=orange,fontsize=10)
for j,y in enumerate(col(r,"signal")):
    a.text(j,y+.05,f"{y:.3f}",color=ink,ha="center",size=10.5)
a.set(xlim=(-.55,2.55),ylim=(1.1,2.13),xticks=x,xticklabels=["Sign","13 bins","25 bins"],
      ylabel="Two-reading statistic",xlabel="Output levels per reading")
a.set_title("Classical recorder, nine preparations",size=12,pad=12)
p=[s for s in d if s["bins"]=="25" and s["order"]!="2"]
y=col(p,"required")/1e6
b.bar(x,y,width=.56,color=[gray,green,blue])
for j,z in enumerate(y):
    b.text(j,z+9,f"{z:.1f} M",color=ink,ha="center",size=10.5)
b.set(ylim=(0,453),xticks=x,xticklabels=["5","7","9"],
      ylabel="Sufficient launches in millions",xlabel="Number of preparations including vacuum")
b.set_title("25 bins, bounded-score guarantee",size=12,pad=12)
fig.savefig(ROOT/"bins.png",dpi=180)
