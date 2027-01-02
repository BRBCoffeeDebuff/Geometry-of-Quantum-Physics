"""51H. What a single monitor misses."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.05),layout="constrained")
a.bar([0,1],[.2,.2],color=blue,width=.58)
z=read("oneblink-pairs")
a.bar([3,4],[float(q["ideal_score"]) for q in z],color=green,width=.58)
a.set(xticks=[0,1,3,4],xticklabels=["One","Mix","One","Mix"],ylabel="Probability",ylim=(0,1.02),title="Same monitor, different sign ceilings")
a.text(.5,.27,"Monitor click",ha="center",color=blue)
a.text(3.5,.44,"Correct sign",ha="center",color="white",bbox=dict(facecolor=green,edgecolor=green,pad=2))
z=read("oneblink-response")
b.plot([100*float(q["eta"]) for q in z],[float(q["single_coefficient"]) for q in z],color=blue,lw=2)
b.axhline(0,color=gray,ls=":")
b.axvline(20,color=gray,ls="--")
b.set(title="A saturated monitor loses the test",xlabel="Guaranteed monitor efficiency (%)",ylabel="Coefficient on single-photon weight")
fig.savefig(ROOT/"oneblink.png",dpi=180)
