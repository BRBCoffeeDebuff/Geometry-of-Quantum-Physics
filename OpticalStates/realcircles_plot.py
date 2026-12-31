import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange
style(plt)
rows=read("realcircles-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.25),layout="constrained")
for d,c in [(3,blue),(8,green),(256,orange)]:
    r=[v for v in rows if int(v["dimension"])==d and int(v["degree"])<=12]
    a.plot([int(v["degree"]) for v in r],[float(v["cost"]) for v in r],"o-",c=c,ms=4,label=f"{d} real coordinates")
a.set(xlabel="Degree of the spherical harmonic",ylabel="Surface cost",title="A linear response costs one")
a.legend(frameon=False,fontsize=9)
r=[v for v in rows if v["degree"]=="2"]
for label,name,c in [("Wrong count","wrong",orange),("Excess surface cost","cost_gap",blue),("Test port","dark",green)]:
    b.loglog([int(v["dimension"]) for v in r],[float(v[name]) for v in r],"o-",c=c,ms=4,label=label)
b.set(xlabel="Real input dimension",ylabel="Cost difference or probability",title="A quadratic wave always fails the count",ylim=(.002,1.5))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"realcircles.png",dpi=180)
