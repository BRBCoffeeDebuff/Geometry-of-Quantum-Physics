import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,green,gray,orange,ROOT,read
style(plt)
q=read("portprice-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.3),layout="constrained")
for K,c in [(1,orange),(2,blue),(6,green),(32,gray)]:
    sub=[t for t in q if int(t["K"])==K]
    a.plot([float(t["M"]) for t in sub],[float(t["best"]) for t in sub],c=c,label=f"{K} ticks" if K>1 else "1 tick")
a.set(title="One state per level",xlabel="Fraction delivered to the other site",ylabel="Best joint return probability",ylim=(-.03,1.05))
a.legend(ncol=2,frameon=False,fontsize=9,loc="lower left")
ex=next(t for t in q if t["extra_label"])
h=[float(ex["best"]),float(ex["extra_label"])]
p=b.bar([0,1],h,color=[orange,blue],width=.55)
b.bar_label(p,fmt="%.3f",padding=5)
b.set(xticks=[0,1],xticklabels=["Simple ladder\n(best possible)","One extra label\n(example)"],ylim=(0,.72),
      title="One tick, half diverted",ylabel="Joint return probability")
fig.savefig(ROOT/"portprice.png",dpi=180)
