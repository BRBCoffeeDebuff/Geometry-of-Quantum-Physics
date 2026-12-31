"""A randomized return and a different boundary cost check."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,ROOT
style(plt)
a=read("orbitreturn-data")
x=[100*float(r["higher"]) for r in a]
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.6,3.9),layout="constrained")
ax.plot(x,[100*float(r["return_at_weight"]) for r in a],c=blue,lw=2.3,label="At exactly this weight")
ax.plot(x,[100*float(r["return_null"]) for r in a],c=orange,lw=2,ls="--",label="At least this weight")
ax.axhline(100/3,c=gray,ls=":",label="Ordinary order two")
ax.set(xlabel="Weight in higher spins (%)",ylabel="Maximum return (%)",title="How often the whole state returns",ylim=(10,36),xlim=(0,100))
ax.legend(frameon=False,fontsize=9)
v=[r for r in read("orbitreturn-checks") if r["order"]=="2" and r["nodes"]=="24"]
labels=["Ordinary","Next spin","10% next","Mixture","12 spins"]
y=list(range(len(v)))
bx.barh(y,[100*float(r["any_negative"]) for r in v],height=.6,color=blue,label="Any negative order")
bx.barh(y,[100*float(r["first_negative"]) for r in v],height=.6,color=orange,label="Only minus one")
bx.set(yticks=y,yticklabels=labels,xlabel="Launches (%)",title="What a single line misses",xlim=(0,46))
bx.invert_yaxis()
bx.legend(frameon=False,fontsize=9,loc="upper right")
fig.savefig(ROOT/"orbitreturn.png",dpi=180)
