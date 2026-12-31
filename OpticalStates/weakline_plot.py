"""Two different observations of the same alternatives."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
a=read("weakline-data")
b=read("weakline-interior")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.2,3.85),layout="constrained")
for L,c in [(1,blue),(3,green),(6,orange),(11,gray)]:
    v=[r for r in a if float(r["p"])<=.5]
    ax.semilogx([float(r["p"]) for r in v],[100*float(r["layers"+str(L)]) for r in v],
                color=c,label=f"{L} scales" if L>1 else "1 scale",lw=2)
ax.legend(frameon=False,fontsize=9)
ax.set(xlabel="Intensity fraction in turned path",ylabel="Order −1 (%)",title="A peak spreads over many settings",xlim=(1.e-8,.5),ylim=(-.5,16))
v=[s for s in b if float(s["radius"])==.83]
bx.semilogx([int(r["layers"]) for r in v],[float(r["adversary"]) for r in v],"o-",color=orange,label="Competing kernel")
bx.axhline(.83**2,c=blue,ls="--",label="Ordinary order two")
bx.legend(frameon=False,fontsize=9)
bx.set(title="A fixed comparison still separates them",xlabel="Number of scales",ylabel="Wave overlap at radius 0.83",ylim=(-.02,.82))
fig.savefig(ROOT/"weakline.png",dpi=180)
