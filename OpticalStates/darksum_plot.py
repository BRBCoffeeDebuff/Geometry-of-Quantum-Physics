"""45E. A dark constraint and its boundary of applicability."""
import matplotlib.pyplot as plt
from common import read,style,blue,gray,green,orange,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.6))
s=read("darksum-data")
for key,c,title,ls in [("example",orange,"Extra response above ½","-"),("ordinary",blue,"Squared law","--")]:
    a.plot([float(q["r"]) for q in s],[float(q[key]) for q in s],ls=ls,c=c,lw=2.4,label=title)
a.axvspan(0,.5,color=blue,alpha=.08)
a.text(.03,.23,"A cancelling path\ncan fit here",fontsize=10,color=blue)
a.set(xlabel="Magnitude of one path",ylabel="Ideal event probability",xlim=(0,1),ylim=(-.02,.66))
a.set_title("All exact cancellations agree",loc="left",weight="bold",fontsize=12)
a.legend(loc="upper left",frameon=False,fontsize=9)
data=read("darksum-lp")
for count,eps,c,mark in [(5,0.,gray,"o"),(6,1e-4,orange,"s"),(6,1e-6,green,"^"),(6,0.,blue,"D")]:
    sel=[q for q in data if int(q["paths"])==count and float(q["eps"])==eps]
    b.semilogy([int(q["n"]) for q in sel],[max(-float(q["lower"]),float(q["upper"])) for q in sel],
               mark+"-",color=c,label=f"{count} paths, "+(f"error {eps:g}" if eps else "exact dark"))
b.set(xlabel="Number of factor-four reductions",ylabel="Largest permitted interaction",ylim=(1e-4,.065))
b.set_title("Weak probes improve a finite check",loc="left",weight="bold",fontsize=12)
b.legend(loc="upper right",frameon=False,ncol=2,fontsize=8.5)
for ax in (a,b):ax.grid(alpha=.15)
fig.tight_layout(pad=1.2,w_pad=2)
fig.savefig(ROOT/"darksum.png",dpi=180)
