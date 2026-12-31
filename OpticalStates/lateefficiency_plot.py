import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,ink

style(plt)
r=read("lateefficiency-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.15),layout="constrained")
for j,c in [(1,blue),(2,green),(5,orange),(12,ink)]:
    u=[x for x in r if x["case"]=="menu_cost" and float(x["efficiency"])==j]
    a.semilogx([float(x["action"]) for x in u],[float(x["value"]) for x in u],
               color=c,lw=2.2,label=str(j)+" settings" if j>1 else "One setting")
a.set(title="Equally spaced efficiency choices",xlabel="Action in calibrated units",ylabel="Total cost / harmonic cost")
a.legend(frameon=False,loc="upper left")
for j,c,l in [(1,blue,"Lowest worst-case cost"),(.5,orange,"Smooth at zero")]:
    u=[x for x in r if x["case"]=="family_cost" and float(x["efficiency"])==j]
    b.semilogx([float(x["action"]) for x in u],[float(x["value"]) for x in u],color=c,lw=2.3,label=l)
b.set(title="The entire efficiency interval",xlabel="Action in calibrated units",ylabel="Total cost / harmonic cost",ylim=(0,45))
b.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"lateefficiency.png",dpi=180)
