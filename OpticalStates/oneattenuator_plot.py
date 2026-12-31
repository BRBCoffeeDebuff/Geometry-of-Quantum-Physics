import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
data=read("oneattenuator-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,4.4),layout="constrained")
for k,c,t in [("1",orange,"Random sign"),("2",blue,"Random phase")]:
    for ax,key,axis in [(a,"curve","t"),(b,"modes","dimension")]:
        r=[v for v in data if v["case"]==key and v["orbit"]==k]
        x=[float(v[axis])*(100 if ax==a else .5) for v in r]
        ax.plot(x,[100*float(v["value"]) for v in r],color=c,label=t,lw=2.4,marker="o" if ax==b else None,ms=4)
for ax in [a,b]:
    ax.axhline(18.9456554,ls="--",color=green,label="Ordinary coherent count rate")
    ax.set_ylabel("Click probability (%)")
a.axvline(12.5,color=gray,lw=1,ls=":")
a.set(xlabel="Transmitted intensity (%)",title="Keep output brightness fixed",ylim=(6,52),xlim=(0,52))
b.set(xlabel="Number of complex input modes",title="Extra modes weaken the bound",xticks=range(1,11))
a.legend(frameon=False)
b.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"oneattenuator.png",dpi=180)
