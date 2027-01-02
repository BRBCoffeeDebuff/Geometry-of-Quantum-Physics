"""53B. Phase masks and the two different failures."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.7),layout="constrained")
r=read("phaseguard-fault")
for key,c,l in [("bare",orange,"No final plate"),("random",green,"Random final plate"),("cal",blue,"Calibration error")]:
    a.semilogx([int(i["m"]) for i in r],[100*float(i[key]) for i in r],marker="o",label=l,color=c)
a.set(xlabel="Paths",ylabel="Error (%)",ylim=(-3,108),title="A reflection that swaps two groups")
a.legend(frameon=False,loc="center right")
r=read("phaseguard-input")
for key,c,l in [("output_only",orange,"Final plate only"),("both",green,"Both plates")]:
    b.semilogx([float(i["error"]) for i in r],[100*float(i[key]) for i in r],marker="o",color=c,label=l)
b.set(xlabel="Wrong fraction on input",ylabel="Error (percentage points)",title="A small input tilt at a balanced splitter",ylim=(-1,32))
b.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"phaseguard.png",dpi=180)
