import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,orange,blue,green
style(plt)
data=[r for r in read("onepartner-data") if r["case"]=="twist"]
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.15),layout="constrained")
for key,label,c in [("generic","Generic input",blue),("special","Aligned input",orange)]:
    a.semilogy([int(r["m"]) for r in data[:8]],[float(r[key]) for r in data[:8]],"o-",c=c,lw=2,label=label)
a.set(xlabel="Number of two-component paths",ylabel="Compatible inputs up to sign",title="How many waves give the same readings?",ylim=(.65,2000))
a.legend(frameon=False,fontsize=9)
m=np.array([int(r["m"]) for r in data])
b.loglog(m,[float(r["gap"]) for r in data],"o",c=orange,label="Measured matrix gap",ms=6)
b.loglog(m,(1-np.cos(np.pi/m))/m,"-",c=blue,label="Analytic gap",zorder=1)
b.set(xlabel="Number of two-component paths",ylabel="Gap in mean power",title="Separation from an orthogonal input")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"onepartner.png",dpi=180)
