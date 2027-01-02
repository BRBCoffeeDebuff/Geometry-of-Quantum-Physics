"""A selected single splitter and higher signed orders."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
a=read("singleturn-data")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.5,3.8),layout="constrained")
x=[100*float(r["t"]) for r in a]
for key,c,label in [("ordinary",blue,"Ordinary pair"),("worst_seen",orange,"Largest among spins 2 to 128")]:
    ax.plot(x,[100*float(r[key]) for r in a],color=c,lw=2,label=label)
ax.axvspan(74.5,75.5,color=green,alpha=.23,label="Calibrated range")
ax.set(xlabel="Transmission (%)",ylabel="Zero order in other arm (%)",xlim=(45,95),ylim=(0,100),title="A balanced splitter can miss the difference")
ax.legend(frameon=False,fontsize=8.6)
r=[v for v in read("singleturn-checks") if float(v["t"])==.75 and int(v["spin"])<=15]
j=[int(v["spin"]) for v in r]
for key,c,label in [("zero",blue,"Resolve zero"),("nonpositive",orange,"Merge zero and negative")]:
    bx.plot(j,[100*float(v[key]) for v in r],color=c,lw=1.4,marker="o",ms=4,label=label)
bx.set(xlabel="Spin of the two-path representation",ylabel="Accepted launches (%)",title="What the meter must distinguish",ylim=(-3,63),xticks=[1,3,5,7,9,11,13,15])
bx.legend(frameon=False,fontsize=9,loc="center right")
fig.savefig(ROOT/"singleturn.png",dpi=180)
