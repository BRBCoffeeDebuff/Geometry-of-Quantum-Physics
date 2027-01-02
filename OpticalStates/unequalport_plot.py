import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green

style(plt)
D=[r for r in read("unequalport-data") if r["C"]=="0.5" and r["p1"]=="0.75"]
v=lambda k:[float(r[k]) for r in D]
fig,(a,b)=plt.subplots(1,2,figsize=(9.5,3.8),layout="constrained")
for key,label,c in [("price_saved","Price saved",blue),("pilot","Equal calibration",orange),
                    ("matched","Matched splitter",green)]:
    a.loglog(v("t"),v(key),color=c,lw=2,label=label,ls=":" if key=="matched" else "-")
a.set_xlabel("Perturbation of report amplitudes")
a.set_ylabel("Saving or unused probability")
a.legend(frameon=False,fontsize=8.5)
b.semilogx(v("t"),v("slope"),lw=2.3,color=blue,label="Computed ratio")
b.axhline(v("limit")[0],ls="--",color=green,label="Limiting slope")
b.set_ylabel("Saving divided by perturbation")
b.set_xlabel("Perturbation of report amplitudes")
b.legend(frameon=False,fontsize=9,loc="lower left")
for ax in (a,b):
    ax.grid(alpha=.17)
fig.suptitle("On unequal inputs the saving can shrink more slowly than the light leak",fontsize=13)
fig.savefig(ROOT/"unequalport.png",dpi=155)
