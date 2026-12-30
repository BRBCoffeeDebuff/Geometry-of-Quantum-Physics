import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,orange,green,gray,ROOT,read
import numpy as np

style(plt)
levels=[t for t in read("smallerstep-levels") if t["d"]=="2" and t["s"]=="4"]
steps=[0,3,2,1]
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.3),layout="constrained")
lo=[float(levels[j]["initial_low"]) for j in steps]+[.2]
x=np.arange(5)
a.bar(x,lo,color=blue,label="Lower level in pair")
a.bar(x,1-np.array(lo),bottom=lo,color="#c5d4df",label="Upper level in pair")
a.set(xticks=x,xticklabels=["0, 4","3, 7","2, 6","1, 5","0, 4"],ylim=(0,1.28),
      ylabel="Conditional probability",xlabel="Source levels in quarter steps",title="All four pairs shift at once")
a.legend(loc="upper center",frameon=False,fontsize=9,ncol=2)
b.bar([0,1],[.25,.75],width=.13,color=blue,label="Field counter")
b.bar([.75],[1],width=.13,color=green,label="Receipt")
b.set(xticks=[0,.75,1],xticklabels=["0","¾","1"],ylim=(0,1.29),xlim=(-.25,1.25),
      xlabel="Energy in field-gap units",ylabel="Probability",title="One qubit on each use")
b.legend(frameon=False,loc="upper center",ncol=2,fontsize=10)
fig.savefig(ROOT/"smallerstep.png",dpi=180)
