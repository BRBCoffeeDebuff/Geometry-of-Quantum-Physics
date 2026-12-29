"""Whole readings versus independent locations."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.5))
fig.subplots_adjust(left=.088,right=.98,bottom=.21,top=.795,wspace=.265)
fig.suptitle("A unit of energy does not determine where three units go",fontweight="bold",fontsize=15,y=.96)
rows=[r for r in read("local-bounds") if r["case"]=="finite"]
x=np.array([float(r["cells"]) for r in rows])
a.plot(x,1/np.sqrt(x),c=blue,lw=2)
a.scatter(x,[float(r["coarse_error"]) for r in rows],c=orange,s=25,zorder=3)
a.set_xscale("log",base=2)
a.set_yscale("log",base=2)
a.set_xticks([4,16,64,256,1024,4096,16384],["4","16","64","256","1,024","4,096","16,384"])
a.set_yticks([.5,.25,.125,.0625,.03125,.015625,.0078125],["½","¼","⅛","1/16","1/32","1/64","1/128"])
a.text(80,.24,"A different model\nat each resolution",fontsize=10,color=orange)
a.set(title="Finite arrays can hide a fractional total",xlabel="Number of equal cells",ylabel="Mean distance to nearest integer")
x=np.arange(4)
for j,(name,col,r) in enumerate(zip(["Independent","Even parity"],[blue,orange],read("local-data")[:2])):
    vals=[100*float(r["p"+str(i)]) for i in x]
    b.bar(x+(j-.5)*.35,vals,width=.34,color=col,label=name)
b.set_xticks(x)
b.set(title="Identical mean and variance",xlabel="Units on the right",ylabel="Probability (%)",ylim=(0,85))
b.legend(loc="upper left",fontsize=10,frameon=False)
fig.text(.5,.04,"Left   The example reaches the bound when each cell mean is calibrated.      Right   Odd counts disappear entirely.",
         color=gray,ha="center",fontsize=10)
fig.savefig(ROOT/"local.png",dpi=180)
