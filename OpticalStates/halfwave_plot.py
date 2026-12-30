"""51C. A supported amplitude and the wrong semicircle."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray
from math import pi

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
z=read("halfwave-angle")
t=[float(r["t"])/pi for r in z]
for k,c,label in [("exact",green,"All orders"),("k2",orange,"Through order 2")]:
    a.plot(t,[float(r[k]) for r in z],color=c,label=label,lw=2,ls="-" if k=="exact" else "--")
a.axvspan(-.5,.5,color=green,alpha=.06)
a.set(title="All probability on the right half",xlabel="Phase error divided by π",ylabel="Density relative to a uniform angle")
a.legend(frameon=False,fontsize=9)
for c,clr,lab in [("0",green,"Two directions"),("1",orange,"One direction retained")]:
    q=[r for r in read("halfwave-data") if r["one_sided"]==c]
    b.loglog([int(r["K"]) for r in q],[float(r["error"]) for r in q],"o-",label=lab,color=clr)
b.axhline(.5,color=gray,ls=":",label="Clock removed")
b.set(title="Cutting off harmonics lets errors in",xlabel="Highest angular order",ylabel="Probability of wrong sign")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"halfwave.png",dpi=180)
