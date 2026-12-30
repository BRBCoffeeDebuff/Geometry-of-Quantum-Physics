import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,orange,green,gray,ROOT,read
import numpy as np

style(plt)
q=read("silentletter-data")
d=np.array([int(a["d"]) for a in q])
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4),layout="constrained")
a.bar(d,[float(t["mean"]) for t in q],color=blue,label="One photon")
a.bar(d,[float(t["vacuum"]) for t in q],bottom=[float(t["mean"]) for t in q],color="#dae5eb",label="Vacuum")
a.set(xlabel="Input dimension",ylabel="Probability",title="At the lowest mean",ylim=(0,1.22),xticks=d)
a.legend(ncol=2,loc="upper center",frameon=False)
b.plot(d,[float(t["Bell"]) for t in q],"o-",color=green,label="Coherent recovery")
b.plot(d,[float(t["counted_Bell"]) for t in q],"o-",color=orange,label="After a number reading")
b.set(xlabel="Input dimension",ylabel="Recovered Bell overlap",title="Same number statistics, same decoder",ylim=(.57,1.06),xticks=d)
b.legend(loc="lower right",frameon=False,fontsize=10)
fig.savefig(ROOT/"silentletter.png",dpi=180)
