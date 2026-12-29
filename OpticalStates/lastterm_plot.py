"""41S. Same shape family with one corrected terminal coefficient."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,ink,green,blue,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,4.65))
fig.subplots_adjust(left=.087,bottom=.19,top=.75,right=.965,wspace=.33)
fig.text(.024,.91,"One traveling wave with three equal weaker moves",fontsize=18,weight="bold")
a.set_title("A small correction to the shape",loc="left",fontsize=13,pad=14)
D=read("lastterm-profile")
for k,ls,label,c in [("designed","-","Designed pulse",green),("naive","--","Plain truncation",orange)]:
    a.plot([float(v["frequency"]) for v in D],[float(v[k]) for v in D],ls=ls,c=c,lw=2.4,label=label)
a.axhline(0,lw=.8,c=ink,zorder=0)
a.set(xlim=(0,8),xlabel="Angular frequency × width",ylabel="Signed amplitude at unit width")
a.legend(loc="upper right",frameon=False)
D=read("lastterm-modes")
b.set_title("The three weaker singular amplitudes",loc="left",fontsize=13,pad=14)
for off,k,c in [(-.17,"design",green),(.17,"plain",orange)]:
    v=[float(x[k]) for x in D[1:]]
    b.bar(np.arange(2,5)+off,v,width=.32,color=c)
    for j,h in enumerate(v):
        b.text(j+2+off,h+.003,f"{h:.3f}",ha="center",fontsize=10)
b.set(xticks=[2,3,4],ylim=(0,.139),xlabel="Orbital pair in decreasing order of strength",ylabel="Singular amplitude")
fig.savefig(ROOT/"lastterm.png",dpi=180)
