"""49U. Directional effects and the sharp two-setting threshold."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,orange,gray,ROOT,read
from sixrays import HEX,SHIFT,vectors,score_bound
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.6),layout="constrained")
for d,c,label in [(0,blue,"First choice"),(SHIFT,orange,"Rotated 30°")]:
    pts=vectors(HEX+d)
    for x,y in pts:a.annotate("",xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle="->",lw=1.65,color=c))
    a.scatter(*pts.T,c=c,s=21,label=label)
a.set(aspect="equal",xlim=(-1.07,1.07),ylim=(-1.08,1.08))
a.axis("off")
a.legend(loc="lower center",bbox_to_anchor=(.5,-.16),ncol=2,frameon=False)
a.set_title("Six directions for each dial choice",fontsize=12,weight="bold")
p=np.linspace(.1,1,181)
u=np.array([score_bound(x)/x for x in p])
b.fill_between(p,u,1,color=orange,alpha=.15)
b.plot(p,u,color=blue,label="Classical record limit")
rows=read("sixrays-bound")
b.scatter([float(i["informative"]) for i in rows],[float(i["lp"]) for i in rows],
          facecolor="white",edgecolor=blue,zorder=3,label="Independent optimization")
b.scatter([15/16],[1],color=orange,s=50,zorder=5,label="Three ideal readers")
b.set(xlabel="Fraction of directional records",ylabel="Phase visibility",ylim=(.96,1.003),xlim=(.08,1.02))
b.set_title("When one earlier record fails",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9,loc="lower left")
fig.savefig(ROOT/"sixrays.png",dpi=180)
