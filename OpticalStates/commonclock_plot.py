import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.7,4.1),layout="constrained")
r=read("commonclock-data")
ax=axes[0]
y=[t for t in r if t["case"]=="dephase"]
x=[float(t["factor"]) for t in y]
for k,l,c in [("relative","Reader shares the drive",green),("local","Light alone",orange)]:
    ax.plot(x,[float(t[k]) for t in y],lw=2,label=l,color=c)
ax.set(title="One fixed total energy",xlabel="Fraction of coherence retained",ylabel="First gate, fraction of all incidents",ylim=(.23,.33))
ax.legend(frameon=False,fontsize=9)
ax=axes[1]
y=[t for t in r if t["case"]=="miss" and float(t["factor"])>=.6]
x=[1-float(t["factor"]) for t in y]
for k,l,c in [("joint_bound","Resolve the energy and phase together",blue),
              ("coarse_bound","Use only totals and phase averages",orange)]:
    ax.plot(x,[max(0,float(t[k])) for t in y],"o-",ms=4,label=l,color=c)
ax.set(title="How much entanglement is guaranteed?",xlabel="Fraction outside the chosen energy",ylabel="Lower bound on negativity")
ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"commonclock.png",dpi=180)
