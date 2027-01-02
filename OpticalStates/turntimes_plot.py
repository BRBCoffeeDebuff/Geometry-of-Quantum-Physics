import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green
style(plt)
data=read("turntimes-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.25),layout="constrained")
for n,c in [(1024,orange),(4096,blue),(16384,green)]:
    r=[v for v in data if v["case"]=="fast" and int(v["ticks"])==n]
    a.loglog([int(v["parameter"]) for v in r],[float(v["accepted"]) for v in r],"o-",ms=4,label=f"{n:,} samples",c=c)
a.set(title="Fixed grids can miss the motion",xlabel="Number of quarter exchanges",ylabel="Fraction passing the test",ylim=(.0005,.5))
a.legend(frameon=False,fontsize=9)
r=[v for v in data if v["case"]=="tilt"]
for label,key,c in [("Generator disagreement","slope",orange),("Largest sampled change","first_full",blue)]:
    b.loglog([float(v["parameter"]) for v in r],[float(v[key]) for v in r],"o-",c=c,label=label,ms=4)
b.set(title="Little motion can have a steep slope",xlabel="Angular rate in chosen time units",ylabel="Matrix norm in corresponding units")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"turntimes.png",dpi=180)
