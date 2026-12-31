"""43O. Two phase experiments on the same surface."""
import matplotlib.pyplot as plt
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
d = read("phasepair-cycle")
fig,(a,b) = plt.subplots(1,2,figsize=(10,4))
for ax,title in [(a,"Imaginary part of a triangle"),(b,"Recovering both signed responses")]:
    ax.set_title(title,loc="left",color=ink,weight="bold",pad=12)
    ax.grid(axis="y",alpha=.18)
for key,c,n in [("cycleA",blue,"Model A"),("cycleB",orange,"Model B")]:
    a.plot([float(x["radius"]) for x in d],[float(x[key]) for x in d],color=c,lw=2.5,label=n)
a.axhline(0,color=gray,lw=1,ls=":")
a.axvline(1,color=gray,lw=1,ls=":")
a.set_xlabel("Pulse strength")
a.set_xlim(0,2.5)
a.legend(frameon=False)
d = read("phasepair-data")
for count,c in [(4,orange),(5,green),(8,blue)]:
    s = [x for x in d if x["model"]=="held" and int(x["angles"])==count]
    b.loglog([float(x["r"]) for x in s],
             [max(float(x["plus_error"]),float(x["minus_error"])) for x in s],
             "o-",color=c,lw=2,label=str(count)+" angles",ms=4)
b.set_xlabel("Pulse strength")
b.set_ylabel("Larger absolute error")
b.legend(frameon=False,loc="lower right")
fig.tight_layout(w_pad=2.8)
fig.savefig(ROOT/"phasepair.png",dpi=180)
