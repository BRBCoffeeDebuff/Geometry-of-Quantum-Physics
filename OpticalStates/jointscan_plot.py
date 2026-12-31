"""46E. Direct tap integration and a physical two-source comparison."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,blue,green,gray,orange,style
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.9))
taps=[r for r in read("jointscan-taps") if int(r["radial"])==36 and
      int(r["origin"])==1 and float(r["r"])==.4]
x=np.arange(4)
for m,col,name in [(0,green,"True pair"),(1,orange,"Reflected scan")]:
    vals=[100*next(float(r["probability"]) for r in taps if
        int(r["reflected"])==m and r["direction"]==k) for k in ("first","second","plus","minus")]
    a.scatter(x+(m-.5)*.16,vals,s=65,color=col,label=name,zorder=4)
a.axhline(0,color=gray,lw=1)
a.set(xticks=x,xticklabels=["First","Second","Sum","Difference"],ylim=(-12.5,20),
      ylabel="Joint event probability (%)",xlabel="Direction sampled at 40%")
a.annotate("Impossible",xy=(3.08,-9.375),xytext=(1.6,-9.65),color=orange,
           arrowprops=dict(arrowstyle="->",color=orange))
a.set_title("A phase reversal fails after mixing",weight="bold",loc="left",fontsize=12)
a.legend(frameon=False,fontsize=10,loc="upper left")
data=read("jointscan-data")
for key,col,lab in [("random",blue,"Random phase"),("fixed",green,"Fixed phase")]:
    xx=[float(i["r"]) for i in data]
    yy=[100*float(i[key]) for i in data]
    b.plot(xx,yy,c=col,lw=2.5,label=lab)
    b.scatter([.4],[yy[80]],s=42,c=col,zorder=3)
    b.text(.425,yy[80]-.45,f"{yy[80]:.3f}%",c=col,ha="left",va="top",fontsize=10)
b.set(ylabel="Quiet main arms with a tap response (%)",xlabel="Fraction of difference power sampled",
      xlim=(0,.65),ylim=(0,19))
b.legend(frameon=False,fontsize=10,loc="upper left")
b.set_title("Two possible sources with identical counts",weight="bold",loc="left",fontsize=12)
fig.tight_layout(pad=1.4,w_pad=2.1)
fig.savefig(ROOT/"jointscan.png",dpi=180)
