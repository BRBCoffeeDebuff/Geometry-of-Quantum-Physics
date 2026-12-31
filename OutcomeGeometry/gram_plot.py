"""Triangle checks versus a centered quadratic witness."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,ink,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.9,5))
fig.subplots_adjust(left=.073,right=.97,top=.755,bottom=.20,wspace=.28)
fig.suptitle("Each triangle fits. All the distances together fail.",
             x=.028,y=.96,fontsize=17,weight="bold",ha="left")
rows = read("gram-pairs")
n = int(np.sqrt(len(rows)))
P = np.array([float(r["rival"]) for r in rows]).reshape(n,n)
d = np.sqrt(np.maximum(0,1-P))
a,b,c=np.indices((n,n,n))
k=(a!=b)&(b!=c)&(a<c)
z=(d[a,b]+d[b,c]-d[a,c])[k]
ax.hist(z,bins=np.linspace(.4,1.4,24),color=green,edgecolor="white")
ax.set_yscale("log")
ax.axvline(z.min(),color=ink,ls=":",lw=1.2)
ax.text(.49,520,"Smallest 0.446",fontsize=10)
ax.set(xlim=(0,1.37),ylim=(.85,2000),xlabel="Sum of two sides minus the third",
       ylabel="Tests at each margin")
ax.set_title("A    No triangle has a negative margin",weight="bold",loc="left",pad=14)
r=read("gram-line")
x = np.array([float(b["coefficient"]) for b in r])
bx.axhline(0,color=ink,lw=.9)
for key,lab,col in [("ordinary","Ordinary",blue),("rival","Alternative",orange)]:
    q=1000*np.array([float(row[key]) for row in r])
    bx.plot(1000*x,q,color=col,lw=2.5,label=lab)
    if key=="rival":
        bx.fill_between(1000*x,q,0,where=q<=0,color=orange,alpha=.12)
bx.text(7,-.21,"Impossible",ha="center",color=orange,size=10)
bx.legend(frameon=False,loc="upper left",fontsize=10)
bx.set(xlim=(-3,17),ylim=(-.38,1.18),xlabel="Weight of the six-outcome comparison (× 1,000)",
       ylabel="Squared length (× 1,000)")
bx.set_title("B    The combined test goes below zero",weight="bold",loc="left",pad=14)
fig.text(.032,.03,"Both calculations use the same 24 preparations. The impossible value is calculated from probabilities, not measured in a laboratory.",
         color=gray,fontsize=10)
fig.savefig(ROOT/"gram.png",dpi=180)
