"""49W. Moving the compatibility boundary by keeping a weak sign."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,blue,orange,gray,read
from splitvote import critical,A,B,D,L
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.3),layout="constrained")
x=np.linspace(.885,.917,300)
a.plot(x,np.sqrt((A*x-D)**2+(B*x)**2)-L,color=orange,lw=2,label="Both kinds of votes")
a.plot(x,A*x-D-L,color=blue,lw=2,label="Agreement only")
a.axhline(0,color=gray,lw=1)
a.axvspan(critical(),critical(0),color=gray,alpha=.15)
a.set(xlabel="Input visibility",ylabel="Excess over the geometric limit")
a.set_title("A narrow interval separates the tests",fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=9)
r=read("splitvote-polygon")[2:]
for k,c,t in [("outer",orange,"Outer polygon"),("inner",blue,"Inner polygon")]:
    b.plot(range(len(r)),[float(i[k]) for i in r],color=c,marker="o",label=t)
b.axhline(critical(),color=gray,ls="--",label="Exact threshold")
b.set(xticks=range(len(r)),xticklabels=[z["sides"] for z in r],xlabel="Number of polygon sides",ylabel="Limiting visibility")
b.set_title("An independent numerical bracket",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"splitvote.png",dpi=180)
