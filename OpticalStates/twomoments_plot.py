import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("twomoments-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.25),layout="constrained")
v=[r for r in D if r["case"]=="curve"]
x=[float(u["k"]) for u in v]
y=[float(u["value"]) for u in v]
a.plot(x,y,lw=2.5,color=blue,label="Best reader at the binary minimum")
a.axhline(.5,color=orange,label="Quantum target",lw=2)
a.fill_between(x,y,.5,where=[q<.5 for q in y],color=green,alpha=.35)
a.annotate("0.49052",xy=(1.2876,.490523),xytext=(1.22,.555),arrowprops=dict(arrowstyle="->",color=gray))
a.set(xlabel="Weight on the quadratic term",ylabel="Mean three-lamp score",xlim=(0,2),ylim=(.476,.66),
      title="The angle alone misses the gap")
a.legend(frameon=False,loc="upper right",fontsize=9)
for j,(case,c) in enumerate([("binary_design",blue),("trine_design",orange)]):
    v=sorted([u for u in D if u["case"]==case],key=lambda x:float(x["gamma"]))
    b.bar([i+.32*(j-.5) for i in range(4)],[float(u["n"]) for u in v],.31,
          label=["Binary","Three lamps"][j],color=c)
b.axhline(1e5,color=gray,ls="--",label="Six-input design for a specific record")
b.set(yscale="log",xticks=range(4),xticklabels=[u["gamma"] for u in v],xlabel="Common visibility",
      ylabel="Sufficient launches per arm",ylim=(1e4,1e26),title="The general test is costly")
b.legend(frameon=False,loc="upper left",fontsize=9)
fig.savefig(ROOT/"twomoments.png",dpi=180)
