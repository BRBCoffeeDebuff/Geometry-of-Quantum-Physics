"""Two checks on the same pulse and a loss of power for bright inputs."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, blue, orange, green, gray, ink

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.65))
fig.subplots_adjust(left=.084,bottom=.22,top=.805,right=.976,wspace=.325)
fig.suptitle("Equal totals can hide different amounts in each mark",fontsize=16,
             y=.98,fontweight="bold")
rows = read("portion-data")
labels = ["1 + 1","½ + 1½","One 2","Four halves\nlocked in pairs"]
rows = [rows[i] for i in (2,4,3,9)]
x=np.arange(len(rows))
for k,col,dx,key in (("first",blue,-.17,"Total check"),("second",orange,.17,"Partition check")):
    y=np.array([float(z[k]) for z in rows])
    ax.bar(x+dx,y,width=.34,color=col,label=key)
    for a,b in zip(x+dx,y):
        ax.text(a-(.05 if k=="first" and b>.01 else 0),b+.012,f"{b:.3f}" if b>1e-8 else "0",ha="center",fontsize=10,color=col)
ax.set_xticks(x,labels)
ax.set(title="Two units arrive on every launch",ylabel="Predicted mean score",ylim=(0,.61))
ax.legend(loc="upper left",frameon=False,fontsize=10)
r=read("portion-tail")
n=[int(z["n"]) for z in r]
bx.set_xscale("log",base=2)
bx.set_yscale("log")
bx.plot(n,[float(z["second_unequal"]) for z in r],"o-",color=orange)
bx.set_xticks(n[::2],[str(v) for v in n[::2]])
bx.axhline(.002,ls="--",color=gray)
bx.text(2.05,.00265,"Bias allowance",fontsize=10,color=gray)
bx.text(20,.055,"Half carry ½ unit,\nhalf carry 1½ units",fontsize=10,color=orange)
bx.set(title="A bright pulse hides the difference",xlabel="Number of marks (log scale)",
       ylabel="Partition score (log scale)",ylim=(.0003,.22))
fig.text(.5,.042,"A locked pair always travels together. Both tests then see one unit, even when the pair has two parts.",
         color=gray,fontsize=10,ha="center")
fig.savefig(ROOT/"portion.png",dpi=180)
