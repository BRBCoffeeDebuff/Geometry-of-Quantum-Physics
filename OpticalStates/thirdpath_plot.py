"""44I. Compare matching marginals with a joint response."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,gray,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11,4.3),gridspec_kw={"width_ratios":[1,1.35]})
for key,col,off,lab in [("ordinary",blue,-.18,"Ordinary"),("control",orange,.18,"Altered")]:
    sub = [r for r in read("thirdpath-marginals") if r["port"]=="0"]
    a.bar(np.arange(4)+off,[float(r[key]) for r in sub],width=.35,color=col,label=lab)
a.set(xticks=range(4),ylim=(0,.55),xlabel="Units received by any one arm",ylabel="Probability")
a.legend(frameon=False,fontsize=9)
a.set_title("Separate readings match",loc="left",weight="bold",fontsize=12)
sub = read("thirdpath-scan")
for key,col,ls in [("altered",orange,"-"),("actual",blue,"--")]:
    b.plot([np.degrees(float(r["theta"])) for r in sub],[float(r[key]) for r in sub],
           color=col,lw=2.5,ls=ls)
b.scatter([120,120],[0,1/3],s=45,color=[blue,orange],zorder=4)
b.text(120,.41,"1/3",color=orange,weight="bold",ha="center")
b.axvline(120,color=gray,ls=":",lw=.9,zorder=0)
b.set(xlim=(0,360),ylim=(-.045,1.04),xticks=np.arange(7)*60,
      xlabel="Opposite phase turns on two arms (degrees)",ylabel="Full return probability")
b.grid(alpha=.12)
b.set_title("A joint phase test separates them",loc="left",weight="bold",fontsize=12)
fig.tight_layout(w_pad=2.4)
fig.savefig(ROOT/"thirdpath.png",dpi=180)
