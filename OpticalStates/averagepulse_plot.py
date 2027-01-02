import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
data=read("averagepulse-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.45),layout="constrained")
for key,c,t in [("ideal",blue,"Bound with exact calibration"),("calibrated",orange,"Bound allowing calibration error")]:
    x=[r for r in data if r["case"]==key and int(r["copies"])<=16]
    a.plot([int(r["copies"]) for r in x],[100*float(r["value"]) for r in x],color=c,label=t,marker="o",ms=3)
a.axhline(20.56526,color=green,lw=2,label="Coherent count prediction")
a.set(xticks=range(2,17,2),xlabel="Independent copies",ylabel="Two or more counts (%)",title="Averaging at fixed wave amplitude")
a.set_ylim(12,64)
a.legend(frameon=False,loc="upper right")
x=[r for r in data if r["case"]=="inputs" and r["extra"]=="0.3"]
for key,c,t in [("value",blue,"Independent amplitudes"),("reference",orange,"Same hidden amplitude")]:
    b.plot([int(r["copies"]) for r in x],[100*float(r[key]) for r in x],color=c,lw=2.5,label=t)
b.axhline(12.228,color=gray,ls="--",label="Fixed Gaussian shift")
b.set(xlabel="Number of copies",ylabel="Rate above a fixed threshold (%)",title="Shared fluctuations survive the mixer",ylim=(11,22.7))
b.legend(frameon=False,loc="center right")
fig.savefig(ROOT/"averagepulse.png",dpi=180)
