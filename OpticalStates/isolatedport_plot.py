import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,gray,green

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.3,4.1),layout="constrained")
a=axes[0]
r=read("isolatedport-controls")
x=[float(v["split"]) for v in r]
for key,label,color in [("ordinary","Ordinary wave",blue),("fourth","Normalized fourth power",orange),("unnormalized","Fourth power with misses",green)]:
    a.plot(x,[float(v[key]) for v in r],label=label,color=color,lw=2)
a.set(xlabel="Fraction of remaining light redirected",ylabel="First-port probability",title="Leave the first output alone",ylim=(.4,1.01))
a.legend(frameon=False,fontsize=9,loc="center",bbox_to_anchor=(.5,.35))
a=axes[1]
r=read("isolatedport-data")
for m,col in [(3,blue),(7,green)]:
    v=[s for s in r if float(s["C"])==0 and int(s["m"])==m]
    a.scatter([100*float(s["e"]) for s in v],[100*float(s["variation"]) for s in v],s=60 if m==3 else 16,color=col,label=f"{m} paths",zorder=3)
x=[j/80 for j in range(501)]
a.plot(x,[10*v**.5 for v in x],color=orange,label="Sharp upper limit")
a.set(xlabel="Mean error at two settings (%)",ylabel="Largest change in probability (%)",title="A tilted input reaches the bound")
a.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"isolatedport.png",dpi=180)
