"""The true dark threshold and the cheaper sufficient inequality."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import ROOT,read,style,blue,orange,green,gray
import numpy as np

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.7,4.25),layout="constrained")
pts = read("floor-pairs")
x = [float(z["dark"]) for z in pts]
y = [float(z["plus"]) for z in pts]
a.scatter(x,y,s=4,alpha=.18,color=blue,linewidth=0)
t = read("floor-test")[0]
cert = {r["quantity"]:int(r["lower_numerator"])/int(r["denominator"]) for r in read("floor-certificate")}
q = cert["least_dark"]
u = np.linspace(float(t["dark_min"]),.754,200)
a.plot(u,.75+(u-q)/cert["score_slope"],color=green,lw=2,label="Supporting line")
a.plot(u,float(t["reference_plus"])-float(t["coefficient"])*(u-u[0])/4,
       color=gray,ls="--",lw=1.7,label="First guarantee")
a.axhline(.75,color=orange,ls=":",lw=1.6)
a.scatter(q,.75,s=37,color=orange,zorder=3)
a.annotate("Sharp threshold", (q,.75),(.724,.7585),ha="center",arrowprops=dict(arrowstyle="-",color=gray))
a.set(xlim=(.685,.754),ylim=(.739,.761),xlabel="Chance of no diverted photon",ylabel="Six-pair plus probability")
a.set_title("A single reading constrains interference",loc="left",weight="bold",pad=12)
a.legend(frameon=False,loc="lower left",fontsize=10)
a.xaxis.set_major_formatter(PercentFormatter(1,decimals=0))
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=1))
rows = read("floor-asymptotic")
for k,c,label in (("Poisson_dark_excess",blue,"Poisson input"),("tied_dark_excess",orange,"Shared all-or-none fluctuation")):
    b.loglog([float(z["L"]) for z in rows],[float(z[k]) for z in rows],"o-",color=c,label=label,lw=2,ms=4)
b.set(xlabel="Mean incident number",ylabel="Excess probability of no diversion",ylim=(1e-6,.6))
b.set_title("Do the fluctuations wash out?",loc="left",weight="bold",pad=12)
b.legend(frameon=False,loc="upper left",fontsize=10)
for ax in (a,b):
    ax.grid(axis="y",alpha=.12)
fig.savefig(ROOT/"floor.png",dpi=180)
