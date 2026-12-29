"""40Y. Energy of charge sectors, records at matched cost and near-minimum errors."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import ROOT,style,read,ink,blue,orange,green,gray
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.,4.1))
data={r["case"]:r for r in read("chargecost-data") if r["p"]=="0.7"}
q=np.array([0,1,2,3])
H=[int(r["energy"]) for r in read("chargecost-lattice") if int(r["q"]) in q]
a.plot(q,H,'o-',color=ink,ms=6,label="Lowest energy")
a.plot([0,2],[0,3],'--',color=orange,lw=2)
a.scatter([1],[1.5],color=orange,s=48,zorder=4)
a.scatter([1],[1],color=green,s=65,zorder=5)
a.annotate("One transfer",xy=(1,1),xytext=(1.33,.45),arrowprops={"arrowstyle":"->","color":green},color=green)
a.annotate("Half blank,\nhalf double",xy=(1,1.5),xytext=(.05,2.55),arrowprops={"arrowstyle":"->","color":orange},color=orange)
a.set(title="Why the minimum matters",xlabel="Net charge to receivers",xticks=q[:3],xlim=(-.14,2.22),
      ylim=(-.2,3.5),ylabel="Energy above the filled state")
for j,(key,label,color) in enumerate([('bent','One bent turn',blue),('two','Two partial turns',orange)]):
    vals=[float(data[key][name]) for name in ['p0','p1','many']]
    b.bar(q[:3]+.17*(2*j-1),vals,width=.34,color=color,label=label)
b.set(title="Same means at twice the cost",xlabel="Particles above the edge",xticks=q[:3],
      xticklabels=['0','1','2+'],ylim=(0,1.36),yticks=[0,.25,.5,.75,1.])
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.legend(frameon=False,loc="upper center",fontsize=10)
rows=read("chargecost-defect")
def col(k):
    return np.array([float(r[k]) for r in rows])
c.plot(col("x"),col("bound"),'--',color=gray,lw=2,label="Upper bound")
c.plot(col("x"),col("bad"),'o-',color=green,ms=4,lw=2,label="Perturbed drive")
c.yaxis.set_major_formatter(PercentFormatter(1,0))
c.set(title="Outside the desired pair of states",xlabel="Excess energy above one",xlim=(-.03,1.02),ylim=(-.05,1.05))
c.legend(frameon=False,loc='lower right',fontsize=10)
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"chargecost.png",dpi=180)
