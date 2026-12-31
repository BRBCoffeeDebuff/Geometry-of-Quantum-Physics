"""51W. One test with all events retained."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.2),layout="constrained")
rows=read("triplet-power")
v=lambda k:[float(r[k])*100 for r in rows]
x=v("efficiency")
a.plot(x,v("error"),color=blue,lw=2,label="Direct trial with losses")
a.axhline(15,color=orange,ls="--",label="Conservative binned floor")
a.axhline(11.01516,color=gray,ls=":",label="Ideal direct trial")
a.set(title="Every launch counts",xlabel="End-to-end efficiency (%)",ylabel="Expected mistakes (%)",ylim=(10,21))
a.legend(frameon=False,fontsize=9)
b.plot(x,v("power"),color=green,lw=2)
b.axvline(95,color=gray,ls=":")
b.set(title="Chance of rejecting the binned model",xlabel="End-to-end efficiency (%)",ylabel="Power for 10,000 trials (%)")
fig.savefig(ROOT/"triplet.png",dpi=180)
