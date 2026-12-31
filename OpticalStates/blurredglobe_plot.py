import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("blurredglobe-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),layout="constrained")
v=[r for r in D if r["case"]=="line"]
x=[float(u["gamma"]) for u in v]
a.plot(x,x,lw=2.5,color=blue,label="Same contrast for every analyzer")
a.plot(x,[float(u["value"]) for u in v],color=orange,lw=2.5,label="Trine at the binary information minimum")
a.set(xlabel="Binary visibility",ylabel="Trine visibility",xlim=(0,1),ylim=(0,1.04),
      title="The extra cost persists at low contrast")
a.legend(frameon=False,loc="upper left",fontsize=9)
for g,c in zip(["0.1","0.5","0.9","0.99"],[orange,blue,green,gray]):
    v=[u for u in D if u["case"]=="legendre" and u["gamma"]==g]
    b.plot([int(u["index"]) for u in v],[abs(float(u["value"])) for u in v],lw=2,
           color=c,marker="o",ms=4,label="Visibility "+g)
b.set(yscale="log",xticks=range(2,17,2),xlabel="Angular harmonic degree",ylabel="Magnitude of coefficient",
      title="A nonzero term can be hard to observe")
b.legend(frameon=False,loc="lower left",fontsize=9)
fig.savefig(ROOT/"blurredglobe.png",dpi=180)
