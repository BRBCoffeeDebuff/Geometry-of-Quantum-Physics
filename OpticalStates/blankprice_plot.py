import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,orange,gray,green,ROOT,read

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.2),layout="constrained")
cases=[r for r in read("blankprice-data") if r["bits"]=="1"]
base=np.zeros(5)
for key,c,l in [("no",gray,"No transfer"),("one",blue,"One step"),("two",orange,"Two steps")]:
    y=np.array([float(r[key]) for r in cases])
    a.bar(np.arange(5),y,bottom=base,color=c,label=l,width=.7)
    base+=y
a.set(xticks=np.arange(5),xticklabels=["Quiet","One","Two","Zero or two","Mixed"],ylim=(0,1.22),title="The same reset, different deposits",ylabel="Probability per launch")
a.legend(loc="upper center",ncol=3,frameon=False,fontsize=9)
r=read("blankprice-thermal")
for key,c,l in [("bath_heat",orange,"Heat in thermal units"),("entropy_reduction",blue,"Entropy reduction in nats")]:
    b.plot([float(v["gap"]) for v in r],[float(v[key]) for v in r],color=c,lw=2,label=l)
b.axhline(np.log(2),color=gray,ls="--",label="One bit in nats")
b.set(title="A different reset with a finite thermal bath",xlabel="Bath energy gap in thermal units",ylabel="Dimensionless cost",xlim=(0,10),ylim=(0,5.2))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"blankprice.png",dpi=180)
