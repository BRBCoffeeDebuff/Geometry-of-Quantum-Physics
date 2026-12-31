"""43L. An error bound at fixed sensitivity and a fast-pulse control."""
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.4,4.2),layout="constrained")
for ax,part,k,title,xlab in [(a,"fixed","cost_gap","Fixed pulse sensitivity","Excess filling cost"),
                             (b,"fast","harmonic","Fixed pulse action","Harmonic number")]:
    data=read("foldbound-"+part)
    x=[float(t[k]) for t in data]
    for col,c,ls,lab in [("discrepancy",blue,"-","Blank probability error"),
                         ("bound",green,"--","Proved bound")]:
        ax.loglog(x,[float(r[col]) for r in data],ls,c=c,lw=2.3,label=lab)
    ax.set(xlabel=xlab,title=title,ylabel="Absolute probability difference")
    if ax==b:
        ax.loglog(x,[float(r["false_bound"]) for r in data],":",lw=2.3,c=orange,label="Square root of excess")
        ax.set_ylim(.009,1.9)
    ax.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"foldbound.png",dpi=180)
