"""52U. A near-perfect dark port and a nonzero calibration floor."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),layout="constrained")
r=read("darkclock-cost")
for key,label,c in [("zero_fail","Achieved, ideal",blue),("perfect_lower","Necessary, ideal",orange)]:
    a.loglog([float(i["a"]) for i in r],[float(i[key]) for i in r],color=c,
             lw=2.5,ls="--" if c==orange else "-",label=label)
a.set(xlabel="Maximum angle × half-width",ylabel="Common-clock trials",title="The short-clock cost grows as 1 / angle²")
a.legend(frameon=False)
rows=read("darkclock-data")
r=[i for i in rows if abs(float(i["a"])-.62831853)<.0001]
b.bar(range(len(r)),[100*float(i["power"]) for i in r],color=[blue,green,blue,orange,orange])
b.axhline(90,ls=":",color=gray,label="Planned power")
b.set_xticks(range(len(r)),[format(100*float(i["bias"]),".2f") for i in r])
b.set(xlabel="Maximum bias per test (percentage points)",ylabel="Power for both tests (%)",ylim=(0,108),title="Calibration can erase the advantage")
b.legend(frameon=False,loc="center right")
fig.savefig(ROOT/"darkclock.png",dpi=180)
