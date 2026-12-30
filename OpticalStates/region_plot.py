"""44K. Uniform and cosine preparations of the same rotating window."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.2))
data = read("region-data")
for col,law,lab in [(blue,"uniform","Uniform"),(green,"half_mixed","Half uniform"),(orange,"cosine","Cosine weighted")]:
    r = read("region-curve")
    a.plot([np.degrees(float(v["t"])) for v in r],[float(v[law if law!="half_mixed" else "mixed"]) for v in r],
           lw=2.4,color=col,label=lab)
    s=[v for v in data if v["law"]==law]
    b.plot([int(v["k"]) for v in s],[float(v["bound"]) for v in s],color=col,lw=2.4)
a.set(xlabel="Phase turn (degrees)",ylabel="Return probability",xticks=np.arange(7)*30)
a.legend(frameon=False,fontsize=9)
b.set(xlabel="Steps in a half cycle",ylabel="Upper bound on uniform share",ylim=(0,1.08))
a.set_title("Same motion, different starting points",weight="bold",fontsize=12,loc="left")
b.set_title("How much uniform sampling survives?",weight="bold",fontsize=12,loc="left")
for ax in (a,b): ax.grid(alpha=.14)
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"region.png",dpi=180)
