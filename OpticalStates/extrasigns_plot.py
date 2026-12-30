"""49Q. Compare a simple switch with a response used in the exact finite law."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,3.9),layout="constrained")
rows=read("extrasigns-cards")
def turns(s):
    return sum(u!=v for u,v in zip(s,s[1:]))
for f,n,c in [(a,1,blue),(b,11,orange)]:
    row=max((r for r in rows if max(turns(r[k]) for k in "ABC")==n),key=lambda r:int(r["charge"]))
    s=max((row[k] for k in "ABC"),key=turns)
    f.step(range(1,19),[1 if t=="+" else -1 for t in s],color=c,where="mid",lw=2,marker="o",ms=4)
    f.set(ylim=(-1.45,1.45),yticks=[-1,1],yticklabels=["−","+"],xticks=[1,4,7,10,13,16,18],
          xlabel="Ordered auxiliary label")
    f.set_title("One switch" if n==1 else "Eleven switches in a rare row",fontsize=12,weight="bold")
    for i in [1,7,13]:f.axvspan(i-.5,i+3.5,color=gray,alpha=.075)
fig.savefig(ROOT/"extrasigns.png",dpi=180)
