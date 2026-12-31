import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green
style(plt)
data=read("radialnoise-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.4),layout="constrained")
for name,c,d,t in [("no_conversion",orange,-.16,"Integer part only"),("cycles",blue,.16,"After cycle count")]:
    x=[r for r in data if r["background"]=="0.04" and r["u"]=="1" and r["case"]==name
       and r["trials"] in ("","100000")]
    j=np.arange(len(x))
    a.bar(j+d,[float(r["value"]) for r in x],.32,color=c,label=t)
a.scatter(j,[float(r["reference"]) for r in x],s=38,marker="_",color="black",label="Poisson",zorder=3)
a.set(xticks=j,xticklabels=[*list(map(str,j[:-1])),"8+"],xlabel="Count in one gate",ylabel="Probability",
      title="The same quiet fraction can hide different counts")
a.legend(frameon=False)
x=[r for r in data if r["case"]=="curve" and r["background"]=="0.04"]
for key,t,c in [("v","Least variance for exact counts",blue),("reference","Linear near blank",green)]:
    b.semilogy([float(r["u"]) for r in x],[float(r[key]) for r in x],lw=2.5,label=t,color=c)
b.set(xlabel="Input action in calibrated units",ylabel="Variance relative to blank",title="Encoding the rate becomes expensive")
b.legend(frameon=False)
fig.savefig(ROOT/"radialnoise.png",dpi=180)
