"""45K. Support of an admissible record and its information cost."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,gray,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.65),gridspec_kw={"width_ratios":[.94,1.25]})
m=16
q=np.array([float(r["law"]) for r in read("quietshare-matrix")
            if r["eff"]=="0.8" and r["M"]==str(m)]).reshape(m,m)
relative=q/np.outer(q.sum(axis=1),q.sum(axis=0))
im=a.imshow(np.ma.masked_where(q==0,relative),origin="lower",extent=(.5,m+.5,.5,m+.5),
            cmap="GnBu",norm="log",interpolation="none")
cb=fig.colorbar(im,ax=a,shrink=.85,pad=.03)
cb.set_ticks([.1,.2,.5,1,2,4],labels=["0.1","0.2","0.5","1","2","4"])
cb.set_label("Ratio to independent records")
a.set(xlabel="Left threshold bin",ylabel="Right threshold bin",xticks=[1,4,8,12,16],
      yticks=[1,4,8,12,16])
a.text(2.1,4,"Two early triggers\nare forbidden",fontsize=10)
a.set_title("A least-correlated pair at 80%",loc="left",fontsize=12,weight="bold")
for e,c in ((1,orange),(.95,blue),(.8,green),(.5,gray)):
    rows=[r for r in read("quietshare-data") if float(r["eff"])==e]
    b.plot([int(r["M"]) for r in rows],[float(r["bits"]) for r in rows],
           color=c,lw=2,marker="o",label=f"{e:.0%}")
    if e<1:
        b.axhline(float(rows[-1]["limit"]),ls=":",lw=1,color=c)
b.set(xscale="log",xlabel="Number of equal steps in transmitted power",
      ylabel="Minimum mutual information (bits)",xticks=[2,4,8,16,32,64],ylim=(-.21,6.4))
b.set_xticklabels([2,4,8,16,32,64])
b.grid(alpha=.13)
b.legend(frameon=False,ncol=2,loc="upper left",title="Detection efficiency")
b.set_title("Perfect detection has no finite limit",loc="left",fontsize=12,weight="bold")
fig.tight_layout(pad=1.25,w_pad=2)
fig.savefig(ROOT/"quietshare.png",dpi=180)
