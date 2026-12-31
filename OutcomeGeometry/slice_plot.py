"""Distinct uses of access to the same through beam."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from common import ROOT,read,style,blue,orange,gray,green

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.6,4.2),layout="constrained")
p = read("slice-curve")
x = [float(r["R"]) for r in p]
for field,c,label in (("plus",blue,"Restore a pair"),("guess",orange,"Guess a different pair")):
    y = [float(r[field]) for r in p]
    a.plot(x,y,color=c,lw=2.4,label=label)
    j = min(range(len(x)),key=lambda j:abs(x[j]-1))
    a.scatter(x[j],y[j],s=32,color=c)
a.set_xscale("symlog",linthresh=.1)
a.set_xticks([0,.1,1,10,64],["0",".1","1","10","64"])
a.minorticks_off()
a.set(xlim=(0,64),ylim=(.475,1.04),xlabel="Mean accessible reference number on the empty setting",
      ylabel="Plus rate or correct guess")
a.legend(loc="lower right",frameon=False,fontsize=10)
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
a.set_title("A little of the retained beam helps",weight="bold",loc="left",pad=10)
q = [r for r in read("slice-data") if float(r["A"])==1]
for key,c,label in (("one",orange,"One photon on average"),("root",green,"Square root of incident number"),
                    ("some",blue,"Half the retained light")):
    sub = [r for r in q if abs(float(r["f"])-dict(one=1/float(r["L"]),root=float(r["L"])**(-.5),some=.5)[key])<1e-11]
    b.loglog([float(r["L"]) for r in sub],[1-float(r["plus"]) for r in sub],
             "o-",lw=2,ms=4,color=c,label=label)
b.set(xlabel="Incident number",ylabel="Fraction at the minus output",ylim=(2e-6,.58))
b.set_title("How much light must the reader get?",weight="bold",loc="left",pad=10)
b.legend(loc="upper right",frameon=False,fontsize=9)
for ax in (a,b):
    ax.grid(axis="y",alpha=.13)
fig.savefig(ROOT/"slice.png",dpi=180)
