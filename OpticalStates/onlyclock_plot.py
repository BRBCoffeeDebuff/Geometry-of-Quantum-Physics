"""51T. Clock weights and their imprint at high orders."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.1,4),layout="constrained")
rows=read("onlyclock-tail")
for m,col in [(2,blue),(3,green),(7,orange)]:
    q=[r for r in rows if int(r["m"])==m and int(r["j"])<16]
    a.semilogy([int(r["j"]) for r in q],[float(r["mass"]) for r in q],"o-",color=col,label=f"{m} choices")
a.set(title="Optimal clocks at the same error penalty",xlabel="Harmonic order",ylabel="Probability of this order")
a.legend(frameon=False,fontsize=9)
q=[r for r in rows if int(r["m"])==2 and 400<=int(r["j"])<=420]
j=[int(r["j"]) for r in q]
b.plot(j,[float(r["jump"]) for r in q],color=blue,ls="--",label="From the arc edges")
b.plot(j,[float(r["actual"]) for r in q],"o",color=orange,label="Direct eigenvector",ms=4)
b.set(title="The high orders retain both arc edges",xlabel="Harmonic order n",ylabel="Coefficient multiplied by n²",xticks=[400,405,410,415,420],ylim=(-1.15,1.6))
b.legend(frameon=False,fontsize=9,loc="upper left",ncol=2)
fig.savefig(ROOT/"onlyclock.png",dpi=180)
