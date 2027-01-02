import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange
style(plt)
rows=read("signeddisk-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.2),layout="constrained")
for name,label,c in [("axis","One dial",green),("two","Sum of two angles",blue),("three","Three signed angles",orange)]:
    r=[v for v in rows if v["case"]==name]
    a.plot([float(v["parameter"]) for v in r],[float(v["cost"]) for v in r],label=label,c=c,lw=2)
a.set(title="Sometimes leaving a dial still matters",xlabel="Chance each dial moves",ylabel="Normalized surface cost",ylim=(.88,3))
a.legend(frameon=False,fontsize=9)
r=[v for v in rows if v["case"]=="rapid"]
for name,label,c in [("cost","Surface cost",blue),("wrong","Wrong count",orange),("dark","Test port",green)]:
    b.loglog([int(v["order"]) for v in r],[float(v[name]) for v in r],"o-",label=label,c=c)
b.set(title="One percent in a faster rotation",xlabel="Turns per cycle of the fast part",ylabel="Cost or probability",ylim=(.001,22))
b.legend(frameon=False,fontsize=9,loc="center left")
fig.savefig(ROOT/"signeddisk.png",dpi=180)
