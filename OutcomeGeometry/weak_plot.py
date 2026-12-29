"""Through-port access and the failure of a mean-only claim."""
import matplotlib.pyplot as plt
from common import read,ROOT,style,gray,orange,green,blue

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.7,4.2),layout="constrained")
rows = [r for r in read("weak-data") if float(r["A"])==.25]
x = [int(r["L"]) for r in rows]
for name,col,ls,lab in (
    ("fock_error",blue,"o-","Definite number"),
    ("independent_error",green,"s-","Independent zero or two"),
    ("shared_error",orange,"^-","Shared zero or two")):
    a.loglog(x,[float(r[name]) for r in rows],ls,lw=2,ms=4,color=col,label=lab)
a.set_xticks(x,list(map(str,x)))
a.legend(frameon=False,fontsize=10,loc="lower left")
a.set(ylim=(1.9e-6,.12),xlabel="Mean incident number",ylabel="Largest overlap error")
a.set_title("The path can approach the ideal",weight="bold",loc="left",pad=12)
data = read("weak-curve")
for key,color,label in (("number",gray,"Definite, either path"),
                        ("coherent1",blue,"Coherent, first path"),
                        ("coherent2",orange,"Coherent, second path")):
    x = [float(r["x"]) for r in data]
    y = [float(r[key]) for r in data]
    b.plot(x,y,ls="--" if color==gray else "-",lw=2.1,color=color,label=label)
b.axvline(0,ls=":",color=gray)
b.set(xlim=(-3,3),ylim=(0,.83),xlabel="Quadrature of the diverted light",ylabel="Density")
b.set_title("The tap can still lose the label",weight="bold",loc="left",pad=12)
b.legend(frameon=False,loc="upper center",fontsize=10)
for ax in (a,b):
    ax.grid(axis="y",alpha=.12)
fig.savefig(ROOT/"weak.png",dpi=180)
