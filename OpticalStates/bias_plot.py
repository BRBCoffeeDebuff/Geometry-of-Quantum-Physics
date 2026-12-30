"""44L. Cost of a classical explanation and finite lower bounds."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.4),gridspec_kw={"width_ratios":[1,1.38]})
data=read("bias-data")
x=np.linspace(-1,1,501)
for d,col,lab,c in [(2,orange,"Circle",np.pi),(3,blue,"Sphere",4)]:
    z=[r for r in data if int(r["d"])==d]
    a.plot(x,c*np.maximum(x,0),lw=2.4,color=col,label=lab)
    k=np.array([int(r["k"]) for r in z])
    h=float(z[0]["limit"])
    b.axhline(h,color=col,lw=1.6,ls="--")
    b.plot(k,[float(r["bits"]) for r in z],marker="o",ms=4,lw=2.2,color=col)
    b.text(1.15,h+.009,f"{lab}   {h:.5f} bits",color=col,fontsize=9)
a.set(xlabel="Alignment with the recorded direction",ylabel="Density relative to uniform",xlim=(-1,1),ylim=(-.1,4.2))
a.set_title("Which directions remain plausible?",weight="bold",fontsize=12,loc="left")
a.legend(frameon=False,fontsize=10)
b.set_xscale("log",base=2)
b.set_xticks(k[::2],k[::2])
b.set(xlabel="Number of polynomial terms",ylabel="Information lower bound (bits)",xlim=(1,1150),ylim=(.7,1.33))
b.set_title("Finite tests approach the exact minimum",weight="bold",fontsize=12,loc="left")
for ax in (a,b): ax.grid(alpha=.14)
fig.tight_layout(w_pad=2.3)
fig.savefig(ROOT/"bias.png",dpi=180)
