"""52Y. How extension and leakage differ."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,green,blue,orange,gray,style
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
f=np.linspace(-2.2,.6,701)
for m,c in [(2,orange),(3,blue),(4,green)]:
    a.plot(f,abs(2+f)+(m-1)*abs(f),label=f"{m} paths",color=c)
a.set(xlabel="Common shift",ylabel="Worst cost for the shifted pair",title="One budget for any mixer")
a.legend(frameon=False)
rows=read("commonbudget-data")
for m,c in [(2,orange),(3,blue),(7,green)]:
    r=[i for i in rows if int(i["m"])==m and int(i["n"])==2]
    b.plot([int(i["k"]) for i in r],[100*float(i["negative"]) for i in r],color=c,marker="o",label=f"{m} paths")
b.set(xlabel="Extra forward and reverse factors (k)",ylabel="Negative order somewhere (%)",title="How a wrong pair orbit reveals itself",ylim=(-5,106))
b.legend(frameon=False,loc="lower right")
fig.savefig(ROOT/"commonbudget.png",dpi=180)
