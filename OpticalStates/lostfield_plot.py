"""47V. Equal distances and a nearly transparent edge."""
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.35),layout="constrained")
for j,c,name in [(0,blue,"Half power at one frequency"),(1,orange,"Equal shares at 20% and 80%")]:
    rows=[r for r in read("lostfield-data") if int(r["case"])==j]
    x=[1+float(r["n"]) for r in rows]
    y=[100*float(r["pair"]) for r in rows]
    a.semilogx(x,y,"o-",color=c,label=name)
    a.annotate(f"{y[3]:.2f}%",(x[3],y[3]),xytext=(6,6),textcoords="offset points",color=c)
a.set(ylim=(0,28),xlabel="1 + mean excitation per mode (log scale)",ylabel="Binary errors per hundred starts")
a.set_title("Equal collected signal, unequal errors",weight="bold",fontsize=13)
a.legend(frameon=False,fontsize=10)
for k,c,name in [(0,blue,"Signal reaches the edge"),(1,orange,"Signal vanishes at the edge")]:
    rows=[r for r in read("lostfield-edge") if int(r["k"])==k]
    b.loglog([float(r["n"]) for r in rows],[float(r["analytic"]) for r in rows],
             color=c,lw=2.3,label=name)
b.axhline(2,color=gray,ls=":",lw=1)
b.set(xlabel="Mean excitation per mode (log scale)",ylabel="Effective squared distance (log scale)")
b.set_title("Almost transparent at one frequency",weight="bold",fontsize=13)
b.legend(frameon=False,fontsize=10,loc="upper left")
fig.savefig(ROOT/"lostfield.png",dpi=180)
