"""43R. First-port weights versus the ability to hide in one input basis."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10,4.3))
data = read("oneport-data")
keys = ["linear","square","cube"]
for i,(tag,c,name) in enumerate([("first",blue,"First port"),("second",green,"Second port")]):
    v = [float(next(x[tag] for x in data if x["m"]=="2" and x["basis"]=="fixed" and x["kind"]==kind and x["grid"]=="7")) for kind in keys]
    bars = a.bar(np.arange(3)+(i-.5)*.35,v,.33,color=c,label=name)
    a.bar_label(bars,labels=[f"{x:.3f}" for x in v],fontsize=10,padding=2)
a.set_xticks(np.arange(3),["Linear","Squared weights","Cubic"])
a.set_ylim(0,1.26)
a.legend(loc="upper left",ncol=2,fontsize=9,frameon=False)
a.set_ylabel("Probability for 70/30 input")
a.set_title("One basis, one shift in every trial",color=ink,loc="left",weight="bold",pad=12)
d = [x for x in read("oneport-average") if x["draws"]=="24576"]
ys = np.arange(4)
for i,x in enumerate(d):
    c = blue if x["m"]=="2" else orange
    b.barh(i,float(x["predicted"]),height=.48,color=c,alpha=.45)
    b.errorbar(float(x["mean"]),i,xerr=2*float(x["se"]),fmt="o",ms=5,color=ink,capsize=5)
    b.text(float(x["mean"])+.015,i,float(x["predicted"]).__format__(".3f"),va="center",fontsize=10)
b.set_yticks(ys,["Two, cubic","Two, fifth","Three, cubic","Three, fifth"])
b.invert_yaxis()
b.set_xlim(0,.77)
b.set_title("Random input bases",color=ink,loc="left",weight="bold",pad=12)
b.set_xlabel("Probability outside single shifts")
b.grid(axis="x",alpha=.16)
a.grid(axis="y",alpha=.16)
a.set_axisbelow(True)
fig.tight_layout(w_pad=2.8)
fig.savefig(ROOT/"oneport.png",dpi=180)
