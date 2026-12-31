import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green
style(plt)
r=read("invisibleturn-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.1),layout="constrained")
h=np.arange(4)
a.bar(h-.18,[float(t["single_mean"]) for t in r[:4]],.36,label="Best sign per input, mean",color=blue)
a.bar(h+.18,[float(t["worst"]) for t in r[:4]],.36,label="One rule, worst input",color=orange)
a.set(xticks=h,xticklabels=["Chain","One link","Odd loop","One arm\nempty"],ylabel="Power modulation",title="A missed arm can conceal a contradiction",ylim=(0,.74))
a.legend(frameon=False,fontsize=9)
r=[v for v in r if v["case"]=="weak"]
for name,label,c in [("worst","Worst input",orange),("single_mean","Best sign per input, mean",blue)]:
    b.loglog([float(t["value"]) for t in r],[float(t[name]) for t in r],"o-",ms=4,c=c,label=label)
b.set(xlabel="Coupling angle on the reversed link (rad)",ylabel="Power modulation",title="A weak contradictory link")
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"invisibleturn.png",dpi=180)
