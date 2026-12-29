"""Two wave histograms become indistinguishable before a joint interference test does."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.5))
fig.subplots_adjust(left=.08,right=.967,top=.75,bottom=.195,wspace=.33)
fig.suptitle("Two very similar wave readings can hide opposite phases",x=.025,y=.961,ha="left",weight="bold",fontsize=17)
rows=read("parity-cats")
def col(k):
    return np.array([float(r[k]) for r in rows])
x=col("a")
a.semilogy(x,col("tv"),"o-",lw=2.2,c=blue)
a.set(xlabel="Separation parameter a",ylabel="Largest probability difference",ylim=(2e-8,1.35))
a.set_title("A    One wave reading",pad=13,loc="left",weight="bold")
a.annotate("1.18 percentage points",xy=(2,col("tv")[3]),xytext=(.63,.00008),
           arrowprops=dict(arrowstyle="->",color=gray),color=blue,fontsize=10)
a.text(.05,.07,"Logarithmic scale",color=gray,transform=a.transAxes,fontsize=9)
for label,key,color in [("Ideal","ideal_gap",green),("95%","gap95",orange),("80%","gap80",blue),("50%","gap50",gray)]:
    b.plot(x,col(key),"o-",label=label,color=color,lw=2,ms=5)
b.set(xlabel="Separation parameter a",ylabel="Difference in odd-count probability",ylim=(-.02,.623))
b.legend(frameon=False,ncol=4,columnspacing=1.2,handlelength=1.4,loc="upper center",fontsize=9.5)
b.set_title("B    Interfere two inputs and count",pad=13,loc="left",weight="bold")
for ax in [a,b]:
    ax.grid(which="major",alpha=.16)
    ax.set_xlim(.38,4.12)
fig.text(.028,.043,"One input stays even. The other switches from even to odd. The percentages in B give the photon collection efficiency.",fontsize=10,color=gray)
fig.savefig(ROOT/"parity.png",dpi=180)
