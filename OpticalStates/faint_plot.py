"""40D. Energy delivered on each attempt and per success."""
import numpy as np
from common import read,style,ROOT,green,gray,blue,orange
import matplotlib.pyplot as plt

style(plt)
rows=read("faint-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.7))
fig.subplots_adjust(top=.726,bottom=.228,left=.076,right=.969,wspace=.32)
fig.text(.035,.914,"Weak action on each attempt can still be expensive",fontsize=19,weight="bold")
fig.text(.035,.84,"Success means a signal and a completely empty outgoing line after a photon launch. Include every attempt in the energy bill.",color=gray)
for method,col,lab in [("compact",blue,"Compact probe, mean cap"),("gauss",orange,"Gaussian, mean cap"),("bounded",green,"Compact, cap at every setting")]:
    data=[r for r in rows if float(r["d"])==1.e-4 and r["design"]==method and r["tag"] in ["low","base","high"]]
    x=[float(r["E"]) for r in data]
    a.plot(x,[100*float(r["joint"]) for r in data],"o-",color=col,label=lab,lw=2)
a.plot(x,[100*float(r["upper"]) for r in data],"o--",color=gray,label="Upper bound",lw=1.5)
a.set(xscale="log",xticks=x,xticklabels=["0.1","1","10"],ylim=(0,13),
      xlabel="Allowed energy per launch  (ℏ/τ)",ylabel="Successes per 100 photons")
a.set_title("One false signal per 10,000 blanks allowed",weight="bold",pad=12,fontsize=12)
a.legend(frameon=False,loc="upper left",fontsize=9)
for tag,col,lab in [("base",green,"Cap fixed at 1"),("sqrt",blue,"Cap falls as √d")]:
    data=[r for r in rows if r["tag"]==tag and r["design"]=="bounded"]
    x=[-np.log10(float(r["d"])) for r in data]
    b.plot(x,[float(r["per_success"]) for r in data],"o-",label=lab,lw=2,color=col)
b.set(yscale="log",xticks=[2,4,8,16,24,32],yticks=10.**np.arange(0,24,4),
      xlabel="Blank allowance  d = 10⁻ⁿ    (axis shows n)",ylabel="Mean energy / success probability  (ℏ/τ)")
b.set_title("Limit every control setting",weight="bold",pad=12,fontsize=12)
b.legend(frameon=False,loc="upper left",fontsize=9.5)
fig.text(.035,.05,"Energy here is added to the wave. The probe, clock, readout and memory have separate costs. The points are calculations.",color=gray,fontsize=10.)
fig.savefig(ROOT/"faint.png",dpi=180)
