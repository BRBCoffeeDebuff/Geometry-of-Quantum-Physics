import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green
style(plt)
data=read("leastpairs-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.2),layout="constrained")
for name,label,c in [("paired","Minimum for certainty",blue),("short_one","One fewer real coordinate",orange)]:
    r=[v for v in data if v["case"]==name]
    a.plot([int(v["ports"]) for v in r],[float(v["certainty"]) for v in r],"o-",c=c,label=label)
a.set(title="The best guarantee for every port",xlabel="Number of ports",ylabel="Smallest achievable peak power",ylim=(.4,1.06))
a.legend(frameon=False,fontsize=9)
r=[v for v in data if v["case"]=="blurred"]
for key,label,c in [("guarantee","Upper limit",green),("fitted_error","Actual fit error",blue)]:
    b.loglog([float(v["total_defect"]) for v in r],[float(v[key]) for v in r],"o",c=c,label=label,ms=4)
b.set(title="Nearly certain ports at minimum dimension",xlabel="Sum of losses from unit peak",ylabel="Largest projection error")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"leastpairs.png",dpi=180)
