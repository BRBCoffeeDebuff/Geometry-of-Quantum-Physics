import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D = read("quietneighbor-data")
fig,ax=plt.subplots(1,2,figsize=(10.5,4.5),layout="constrained")
for j,(name,title,key) in enumerate((("biased","Biased first reading","high"),("blend","Fair but nonlinear feedback","neutral"))):
    for rule,c,lab in ((name,orange,"Alternative"),("probe",blue,"Standard probe")):
        rows=[r for r in D if r["case"]=="balanced" and r["rule"]==rule]
        x=np.array([float(r["h"]) for r in rows])
        y=np.array([float(r[key]) for r in rows])
        ax[j].plot(x,100*y,lw=2.3,color=c,label=lab,marker="o",markevery=5,ms=4)
    ax[j].set(xlabel="Fraction of the first change seen at port two",title=title,
              ylim=(-7.4,1.),xlim=(-.03,1.03))
    ax[j].grid(alpha=.15)
    ax[j].legend(loc="lower left",frameon=False,fontsize=10)
ax[0].set_ylabel("Stretch rate change (percentage points)")
ax[1].set_ylabel("Neutral rate change (percentage points)")
fig.savefig(ROOT/"quietneighbor.png",dpi=175)
