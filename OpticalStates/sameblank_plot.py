"""44H. Equal-event comparison and high-order numerical instability."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11,4.4))
rows = read("sameblank-controls")
for name,kind,lab,col,ls in [("regular","blank","Two units, both tests",blue,"-"),
        ("cusp","blank","Alternative, direct blank",orange,"-"),
        ("cusp","balanced","Alternative, return",orange,"--")]:
    sub = [r for r in rows if r["law"]==name]
    x = [float(r["p"]) for r in sub]
    y = [float(r[kind]) for r in sub]
    a.plot(x,y,color=col,lw=2.5,ls=ls,label=lab)
a.plot([.64,.64],[0,.36],color=gray,ls=":")
a.scatter([.64,.64],[0,.36],color=orange,s=36,zorder=5)
a.set(xlim=(0,1),ylim=(-.04,1.03),xlabel="Wave fraction sent to the tested port",ylabel="Probability of a blank")
a.legend(frameon=False,fontsize=9)
a.set_title("One blank, measured two ways",loc="left",weight="bold",fontsize=12)
a.grid(alpha=.12)
rows = read("sameblank-noise")
for e,col in zip((1e-6,1e-9,1e-12),(orange,blue,green)):
    sub = [r for r in rows if float(r["eps"])==e]
    b.semilogy([int(r["n"]) for r in sub],[float(r["error"]) for r in sub],
               lw=2.4,color=col,label=rf"Input error $10^{{{int(np.log10(e))}}}$")
b.axhline(1,ls=":",lw=1,color=gray)
b.set(xlim=(1,32),xlabel="Total in units",ylabel="Error in inferred levels")
b.legend(frameon=False,fontsize=9)
b.grid(alpha=.12)
b.set_title("Small mean errors can grow",loc="left",weight="bold",fontsize=12)
fig.tight_layout(w_pad=2.3)
fig.savefig(ROOT/"sameblank.png",dpi=180)
