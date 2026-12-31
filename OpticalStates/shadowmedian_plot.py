import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray,ink
style(plt)
D=read("shadowmedian-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.4),layout="constrained")
z=np.array([[-.9,-.25],[.55,-.61],[.04,1.03],[.69,.65]])
for j,p in enumerate(z):
    a.plot([p[0],p[0]],[-1.05,p[1]],color=gray,ls=":",lw=1.3)
    a.plot(p[0],p[1],"o",color=blue,ms=9)
    a.plot(p[0],-1.05,"o",color=green,ms=7)
a.axhline(-1.05,lw=1,color=ink)
a.plot([.04,.55],[-1.05,-1.05],color=orange,lw=4)
a.text(.30,-1.27,"Projected medians",ha="center",color=orange)
a.set(xlim=(-1.25,1.13),ylim=(-1.38,1.28),title="One center for each viewing direction")
a.axis("off")
v=[u for u in D if u["case"]=="apex"]
b.plot([float(u["other"]) for u in v],[float(u["value"]) for u in v],lw=2.5,color=blue,label="Tripod with a fourth point")
b.axhline(np.sqrt(3)/2,color=orange,ls="--",lw=2,label="Trine upper bound")
b.axhline(np.sqrt(2/3),color=green,ls=":",lw=2,label="Guaranteed for all analyzers")
b.set(xlim=(0,.5),ylim=(.80,1.02),xlabel="Weight of the fourth point",ylabel="Ratio of the two costs",
      title="A test family between three and four")
b.legend(frameon=False,loc="upper left",fontsize=9)
fig.savefig(ROOT/"shadowmedian.png",dpi=180)
