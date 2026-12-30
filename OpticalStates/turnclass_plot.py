"""43U. Topological degree and excess over the joint minimum."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.4,4.4))
names = ["linear","distort","scalar","fold","tensor2","tensor3"]
data = {x["model"]:x for x in read("turnclass-data")}
r = np.arange(len(names))
a.barh(r,[float(data[k]["fiber"]) for k in names],height=.55,color=blue)
a.scatter([float(data[k]["ray"]) for k in names],r,s=42,c=orange,marker="D",label="From rays")
a.set_yticks(r,["Identity","Unequal gains","Extra phase","Fold","Tensor pair","Tensor triple"])
a.set_xticks([0,1,2,3])
a.set_xlim(0,3.6)
a.invert_yaxis()
a.set_title("Counting common turns",loc="left",weight="bold",color=ink,pad=12)
a.set_xlabel("Winding of the vector")
a.legend(loc="upper right",frameon=False)
for j,(key,c,lab) in enumerate([("ordinary",green,"Ordinary basis"),("mixed",orange,"Balanced mixer")]):
    vals = [max(0,float(data[k][key])-float(data[k]["fiber"])) for k in names]
    b.barh(r+(j-.5)*.34,vals,height=.33,color=c,label=lab)
b.set_yticks(r,[])
b.invert_yaxis()
b.set_xlabel("Excess harmonic cost")
b.set_title("A second basis exposes a defect",loc="left",weight="bold",color=ink,pad=12)
b.legend(loc="lower right",frameon=False,fontsize=10)
b.set_xlim(0,.035)
for ax in (a,b):
    ax.grid(axis="x",alpha=.16)
    ax.set_axisbelow(True)
fig.tight_layout(w_pad=2.1)
fig.savefig(ROOT/"turnclass.png",dpi=180)
