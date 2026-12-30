"""47T. Orthogonal but visibly overlapping signals and their preparation prices."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.35),layout="constrained")
data=read("foldedruler-wave")
x=np.array([float(r["x"]) for r in data])
u=np.array([float(r["amplitude"]) for r in data])
a.axhline(0,color=gray,lw=.8)
a.plot(x-1,u,color=blue,label="Left",lw=2)
a.plot(x+1,u,color=orange,label="Right",lw=2)
v=u[100:]*u[:-100]
for c,mask in [(green,v>0),(orange,v<0)]:
    a.fill_between(x[50:-50],0,v,where=mask,color=c,alpha=.48,interpolate=True)
a.set(xlim=(-4,4),ylim=(-.18,1.21),xlabel="Position reading",ylabel="Signed amplitude")
a.set_title("The shaded products cancel",weight="bold",fontsize=13)
a.legend(frameon=False,ncol=2,loc="upper center")
data=sorted(read("foldedruler-data"),key=lambda r:float(r["d"]))
for key,c,marker,name in [("position",orange,"o","Read position"),("base",gray,"s","Folded vacuum"),
                           ("upper",blue,"o","Best coherent reading")]:
    b.semilogy([float(r["d"]) for r in data],[float(r[key]) for r in data],color=c,
               marker=marker,label=name,lw=2)
b.set(xlabel="Spacing in pointer units",ylabel="Mean preparation excitation (log scale)")
b.set_title("A different measurement costs less to prepare",weight="bold",fontsize=12)
b.legend(frameon=False,fontsize=10)
fig.savefig(ROOT/"foldedruler.png",dpi=180)
