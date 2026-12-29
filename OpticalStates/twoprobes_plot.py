"""42K. Contrast to vacuum versus agreement of two local signs."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,ink,blue,green,orange

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.85))
fig.subplots_adjust(left=.083,right=.98,bottom=.18,top=.75,wspace=.3)
fig.text(.04,.91,"Two local signs can reveal what each one misses",fontsize=17,color=ink,weight="bold")
r=read("twoprobes-data")
x=[float(d["D"]) for d in r]
for k,c,lab,marker in [("gap",blue,"Best real quadrature","o"),
                        ("fixed_gap",orange,"Two fixed probes","x")]:
    ax.loglog(x,[float(v[k]) for v in r],color=c,lw=2 if k=="gap" else 0,
              label=lab,marker=marker,ms=8 if k=="fixed_gap" else 6,mew=2,mfc="white")
ax.set_xticks([3,6,10,20,40,80],["3","6","10","20","40","80"])
ax.minorticks_off()
ax.set_title("Two shifts compared with vacuum",fontsize=11.5,pad=14)
ax.legend(frameon=False,fontsize=9)
ax.set_xlabel("Window separation")
ax.set_ylabel("Difference of Gaussian divergences (nats)")
p=next(v for v in read("twoprobes-bits") if v["A"]=="0.25" and v["D"]=="4")
names=["Same","Opposite","Independent","Blank"]
vals=[100*float(p[a]) for a in ("plus","minus","independent_sign","blank")]
ay.barh(np.arange(4),vals,color=[blue,orange,green,"#82939e"],height=.55)
for i,v in enumerate(vals):
    ay.text(v+1,i,f"{v:.1f}%",va="center",fontsize=10)
ay.axvline(50,ls=":",color=ink,alpha=.7)
ay.set_yticks(np.arange(4),names)
ay.invert_yaxis()
ay.set_xlim(0,69)
ay.set_title("Random overall sign on every launch",pad=14,fontsize=11.5)
ay.set_xlabel("Predicted agreement of the two sign bits (%)")
fig.savefig(ROOT/"twoprobes.png",dpi=180)
