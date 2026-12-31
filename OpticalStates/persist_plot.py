"""Delay dependence and asymptotic sharpness."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.95))
fig.subplots_adjust(top=.76,bottom=.18,left=.09,right=.97,wspace=.31)
fig.text(.04,.91,"Can a traveling pulse keep its contrast?",fontsize=18,weight='bold',color=ink)
def values(x,k):
    return np.array([float(r[k]) for r in x])

d=read("persist-data")
S=values(d,"S")
for key,colour,label,ls in [("bound",gray,"density bound","--"),("matched",green,"sharp lines","-"),
                             ("mixed",orange,"40% stored","-"),("band",blue,"traveling band","-")]:
    a.loglog(S,values(d,key),ls,color=colour,label=label,lw=2.1,marker='o' if key=="band" else None,ms=4)
a.set(xlabel="Longest wait  S",ylabel="Contrast  2P(+) − 1",xlim=(10,800),ylim=(1.e-8,1.8))
a.set_title("A fixed source, longer observation",weight='bold',color=ink,pad=14,fontsize=12.5)
a.legend(frameon=False,ncol=1,loc="lower left",fontsize=9.6,handlelength=1.6)
d=read("persist-comb")
for j,(k,col) in enumerate([(16,green),(9,blue),(5,orange),(3,gray)]):
    x=[r for r in d if r["bands"]==str(k)]
    q=values(x,"q")
    y=values(x,"ratio")
    b.semilogx(q,y,color=col,marker='o',ms=4,lw=2)
    b.text(36,y[-1],str(k)+" bands",color=col,va="center",fontsize=10)
b.axhline(1,color=gray,ls="--",lw=1.3)
b.set_title("How closely can waves approach it?",weight='bold',color=ink,pad=14,fontsize=12.5)
b.set(xlabel="Wait × bandwidth of one band / 2π",ylabel="Contrast / density bound",
      ylim=(0,1.06),xlim=(1,98))
b.set_xticks([1,4,12,30],labels=[1,4,12,30])
b.minorticks_off()
fig.savefig(ROOT/"persist.png",dpi=180)
