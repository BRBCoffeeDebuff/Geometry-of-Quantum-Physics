import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,green,blue,orange
style(plt)
rows=read("twogroups-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.2),layout="constrained")
r=[v for v in rows if v["case"]=="all_modes" and v["arms"]=="3"]
d=[v["levels"] for v in r]
y=[float(v["dark"]) for v in r]
a.bar(d,y,color=blue,width=.57)
a.axhline(1/16,ls="--",lw=1.5,c=green,label="1 in 16")
a.text(0,.003,"0",ha="center",c=orange)
a.set(xlabel="Number of dial settings",ylabel="Smallest dark-port probability",title="Testing every unwanted mode on three arms",ylim=(0,.1))
a.legend(frameon=False,fontsize=9)
r=[v for v in rows if v["case"]=="spike"]
for label,j,col in [("Fixed start","at_zero",orange),("Random start","wrong",blue),("Upper bound for random start","cap",green)]:
    b.semilogy([int(v["levels"]) for v in r],[float(v[j]) for v in r],"o-",label=label,c=col)
b.set(xlabel="Number of dial settings",xticks=[4,6,8,10,12,16],ylabel="Wrong count probability",title="A defect at just one setting",ylim=(3e-4,.7))
b.legend(frameon=False,fontsize=9,loc="lower left")
fig.savefig(ROOT/"twogroups.png",dpi=180)
