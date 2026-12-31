import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green
style(plt)
data=read("spherepair-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),layout="constrained")
v=[u for u in data if u["case"]=="curve"]
for key,c,label,ls in [("reference",blue,"Wave and one optimal setting","-"),
                       ("other",green,"Two exact nulls","--"),
                       ("value",orange,"All binary settings","-")]:
    a.plot([np.degrees(float(u["angle"])) for u in v],[float(u[key]) for u in v],color=c,
           label=label,ls=ls,lw=2.4)
a.set(xlim=(0,180),xticks=[0,45,90,135,180],ylim=(0,1.04),xlabel="Angle between input arrows (degrees)",
      ylabel="Overlap",title="What one classical record can retain")
a.legend(frameon=False,fontsize=9)
v=[u for u in data if u["case"]=="small"]
for key,c,label,ls in [("value",orange,"Cosine density","-"),("reference",blue,"Small-angle formula","--"),
                       ("other",green,"Wave",":")]:
    b.plot([float(u["k"]) for u in v],[float(u[key]) for u in v],lw=2.4,label=label,color=c,ls=ls)
b.set(xscale="log",xlim=(.25,1e-5),xlabel="Sine of half the angle, decreasing →",
      ylabel="Overlap loss / squared sine",title="The sharp edge costs more at close range")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"spherepair.png",dpi=180)
