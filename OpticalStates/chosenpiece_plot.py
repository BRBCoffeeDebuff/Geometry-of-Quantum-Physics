import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
q=read("chosenpiece-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.4),layout="constrained")
sel=[next(t for t in q if t["amounts"]==name and t["step"]=="1" and t["choice"]==who and t["dust"]=="0")
     for name,who in [("1-99","1"),("1-99","2"),("1","1")]]
x=np.arange(3)
a.bar(x-.17,[float(t["port1"]) for t in sel],width=.34,color=blue,label="Chance of lamp one")
a.bar(x+.17,[float(t["mean_lit"]) for t in sel],width=.34,color=orange,label="Mean share at lit lamp")
a.set(xticks=x,xticklabels=["Follow 1%","Follow 99%","One piece"],title="The lamps alone agree",ylim=(0,1.25))
a.legend(frameon=False,fontsize=9,ncol=2,loc="upper center")
b.plot([0,1],[1/3,1],color=green)
pts=[t for t in q if t["piece_fraction"]]
b.scatter([float(t["piece_fraction"]) for t in pts],[float(t["mean_lit"]) for t in pts],s=17,color=blue)
b.set(xlabel="Mean share of the selected piece",ylabel="Mean share at the lit lamp",title="A second reading reveals the difference",xlim=(-.03,1.03))
fig.savefig(ROOT/"chosenpiece.png",dpi=180)
