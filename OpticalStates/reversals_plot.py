"""45M. Explicit encodings and the danger of bounding only the average."""
import numpy as np
import matplotlib.pyplot as plt
from reversals import build
from common import read,style,blue,green,orange,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.6))
A,p=build(16,[2,2])
for j in range(A.shape[1]):
    a.step(np.arange(17),len(p)-1-j+.55*A[:,j],where="post",lw=2,color=[blue,orange,green][min(j,2)])
a.set(yticks=np.arange(len(p))+.25,yticklabels=[f"{v:.4g}" for v in p[::-1]],
      xlabel="Power in sixteenths",ylabel="Probability of this instruction",xticks=np.arange(0,17,2))
a.grid(axis="x",alpha=.15)
a.set_title("Each instruction switches differently",loc="left",weight="bold",fontsize=12)
a.text(1,4.84,"Up means the lamp is on",fontsize=10,color=gray)
a.set_ylim(-.2,5.3)
for k,c,label in [(0,gray,"0"),(1,orange,"≤ 1"),(2,blue,"≤ 2"),(3,green,"≤ 3")]:
    r=[v for v in read("reversals-scales") if int(v["budget"])==k]
    b.plot([int(v["log_steps"]) for v in r],[float(v["bits"]) for v in r],c=c,lw=2,label=label)
b.set(xscale="log",yscale="log",xlabel="Bits of power resolution (log₂ steps)",
      ylabel="Bits in the constructed instruction",xticks=[2,4,8,16,32,64,128,256,512],
      yticks=[2,4,8,16,32,64,128,256,512])
b.set_xticklabels([2,4,8,16,32,64,128,256,512],fontsize=9)
b.set_yticklabels([2,4,8,16,32,64,128,256,512],fontsize=9)
b.grid(alpha=.16)
b.legend(title="Mean reversals",loc="upper left",fontsize=9,title_fontsize=10,ncol=2,frameon=False)
b.set_title("A small allowance changes the cost",loc="left",weight="bold",fontsize=12)
fig.tight_layout(pad=1.15,w_pad=2.1)
fig.savefig(ROOT/"reversals.png",dpi=180)
