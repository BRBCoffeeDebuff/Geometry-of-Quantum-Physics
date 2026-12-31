import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.3,4.1),layout="constrained")
a=axes[0]
r=[v for v in read("almostalone-tilt") if v["m"]=="7"]
x=[float(v["summed_drift"]) for v in r]
a.loglog(x,[float(v["bound"]) for v in r],"o-",color=blue,label="Guarantee, capped at one")
a.loglog(x,[float(v["variation"]) for v in r],"o-",color=orange,label="Tilt with repaired calibrations")
a.axhline(.05,ls=":",color=gray)
a.set(xlabel="Sum of worst output drifts",ylabel="Total variation",title="Small uniform drift gives a bound")
a.legend(frameon=False,fontsize=9)
a=axes[1]
r=[v for v in read("almostalone-rare") if v["m"]=="3"]
x=[float(v["width"]) for v in r]
a.loglog(x,[float(v["mean_drift_cap"]) for v in r],"o-",color=green,label="Bound on mean drift sum")
a.loglog(x,[float(v["largest_change"]) for v in r],"o-",color=orange,label="Change at the central setting")
a.set(xlabel="Half-width of the altered settings",ylabel="Probability difference",title="A small mean can miss a large fault",ylim=(5e-7,2))
a.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"almostalone.png",dpi=180)
