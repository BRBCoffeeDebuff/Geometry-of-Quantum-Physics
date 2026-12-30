"""44P. Exact asymptotic theorem versus a particular implementation."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,orange,green,blue,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,4.35))
sel=[row for row in read("sendbits-rates") if row["d"]=="3" and row["visibility"]=="1"]
n=np.array([int(r["n"]) for r in sel])
a.plot(n,[float(r["upper"]) for r in sel],color=blue,marker="o",ms=4,label="Proved upper bound")
a.axhline(float(sel[0]["rate"]),color=green,lw=2,label="Minimum rate, 1.27865…")
a.set(xscale="log",xlabel="Systems per message",ylabel="Expected bits per system",ylim=(.95,7.1))
a.set_xticks([1,4,16,64,256,1024],["1","4","16","64","256","1024"])
a.legend(frameon=False,fontsize=9)
a.set_title("The message gets shorter per system",fontsize=11,weight="bold",loc="left")
for j,(mode,title,c) in enumerate([("race","Full search",blue),("reject","Rejection sampler",green),("cut","Four proposals",orange)]):
    r=[r for r in read("sendbits-data") if r["d"]=="3" and r["visibility"]=="1" and r["mode"]==mode and r["trials"]=="50000"]
    vals=[float(x["tv"])*100 for x in r]
    b.bar(np.arange(3)+.23*(j-1),vals,width=.215,color=c,label=title)
b.set(xticks=[0,1,2],xticklabels=["1","2","3"],xlabel="Systems per message",ylabel="Joint distribution error (%)",ylim=(0,42))
b.legend(frameon=False,fontsize=9,loc="upper left")
b.set_title("Cutting the search changes the answers",fontsize=11,weight="bold",loc="left")
for ax in (a,b):
    ax.grid(axis="y",alpha=.15)
fig.tight_layout(pad=1.45,w_pad=2.3)
fig.savefig(ROOT/"sendbits.png",dpi=180)
