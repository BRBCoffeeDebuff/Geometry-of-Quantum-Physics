"""50A. Positive memory cost, varying the target measurements."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,ROOT,blue,orange,green,read
from qubitshare import weight
style(plt)
fig,a=plt.subplots(figsize=(8.9,4.4),layout="constrained")
v=np.linspace(.935,1,401)
r=read("qubitshare-data")
for k,c in [(1,blue),(15/16,orange),(.6,green)]:
    a.plot(v,[weight(k,t) for t in v],lw=2.4,color=c,label=f"{100*k:g}% directional records")
    p=[t for t in r if float(t["rate"])==k and float(t["visibility"])>=v.min()]
    a.scatter([float(t["visibility"]) for t in p],[float(t["lp"]) for t in p],
              edgecolor=c,facecolor="white",s=32,zorder=3)
a.set(xlim=(.934,1.002),ylim=(-.045,1.06),xlabel="Device visibility",
      ylabel="Minimum fraction retaining a qubit")
a.set_title("Two choices separated by 30°",weight="bold",fontsize=13)
a.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"qubitshare.png",dpi=180)
