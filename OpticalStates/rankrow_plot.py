"""41Y. Visibility and sensitivity of two independent rank diagnostics."""
from common import style,read,ink,green,orange,blue,ROOT
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.75))
fig.subplots_adjust(left=.08,right=.965,bottom=.18,top=.75,wspace=.3)
fig.text(.025,.91,"Can we tell when one more shape is present?",weight="bold",size=17,color=ink)
for a,color in [(1.5,blue),(3.2,orange)]:
    q=[v for v in read("rankrow-data") if float(v["a"])==a and v["case"]=="extra"]
    ax.semilogy(range(1,5),[float(v["ratio"]) for v in q],lw=2.4,marker="o",
                label="Pitch "+str(a),color=color)
ax.axhline(1.e-10,ls=":",color=ink,lw=1.3)
ax.text(1.05,1.7e-10,"Numerical rank threshold",size=10)
ax.set_ylim(5e-11,.04)
ax.set_xticks(range(1,5))
ax.set_xlabel("Assumed number of shapes")
ax.set_ylabel("Smallest / largest Gram eigenvalue")
ax.set_title("The extra direction becomes hard to see",pad=14)
ax.legend(frameon=False,loc="upper right")
q=[v for v in read("rankrow-phase") if float(v["offset"])<=.2]
for f,c,l in [("pure",blue,"Constant shape"),("mixture",green,"Equal mixture")]:
    x=[float(v["offset"]) for v in q]
    y=[float(v[f])*1000 for v in q]
    ay.plot(x,y,lw=2.2,marker="o",ms=4,color=c,label=l)
ay.axhline(1.6001947,color=ink,ls=":",lw=1.3)
ay.text(.008,1.8,"Decision midpoint",size=10)
ay.set_title("A phase error fills the dark output",pad=14)
ay.set_xlabel("Error in relative phase (radians)")
ay.set_ylabel("Matches per 1,000 launches")
ay.set_ylim(-.15,6.5)
ay.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"rankrow.png",dpi=180)
