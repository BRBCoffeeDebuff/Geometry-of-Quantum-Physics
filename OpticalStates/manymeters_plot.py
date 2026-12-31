import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
q=read("manymeters-data")
s=[t for t in q if t["case"]=="central_set"]
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.5),layout="constrained")
a.plot([int(t["n"]) for t in s],[100*float(t["excluded"]) for t in s],".",color=blue,ms=3.8)
a.axhline(5,color=orange,ls="--",label="Allowed tail")
a.set(xscale="log",xlabel="Number entering the splitter",ylabel="Excluded marginal probability (%)",title="Exact checks below 1,600 photons",ylim=(0,5.6))
a.legend(loc="center right",frameon=False)
s=[t for t in q if t["case"]=="design"]
x=[0,1,2]
v=[float(t["score"]) for t in s]
bar=b.bar(x,v,width=.52,color=[green,orange,blue])
b.bar_label(bar,fmt="%.3f",padding=3)
b.axhline(.6375,color=gray,ls="--",label="Ceiling without single photons")
b.set(xticks=x,xticklabels=["Pure single","0.5% pairs","0.01% pairs"],ylabel="Expected score per launch",ylim=(0,1.08),title="Ordinary counters at 82% efficiency")
b.legend(frameon=False,fontsize=9,loc="upper center")
fig.savefig(ROOT/"manymeters.png",dpi=180)
