"""A basis calibration can force weak directions while missing finite-amplitude errors."""
from common import ROOT,style,read,blue,orange,gray,green
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,5.4))
fig.subplots_adjust(left=.078,right=.963,top=.70,bottom=.17,wspace=.33)
fig.text(.043,.91,"Two calibrated inputs fix a weak direction, with a price in trials",size=15.8,weight="bold")
fig.text(.043,.82,"A cap that leaves each mode alone changes a strong 70/30 mixture. The guaranteed flag rate falls as more modes share the pulse.",color=gray,fontsize=10.7)
r=[t for t in read("basis-data") if float(t["f"])==.7]
col=lambda k:np.array([float(t[k]) for t in r])
x=col("r")
a.plot(x,col("ordinary"),color=blue,lw=2.3,label="Ordinary source")
a.plot(x,col("vacuum"),color=orange,lw=2.1,marker="o",ms=3.7,label="Joint cap")
a.axvline(1/col("L")[0],color=gray,ls=":",lw=1.3)
a.set(xlabel="Input amplitude",ylabel="Vacuum match probability",ylim=(.3,1.07))
a.legend(frameon=False,loc="lower left",fontsize=10)
a.set_title("The two sources agree near silence",size=12,pad=12)
for loss,c,l in [(.01,blue,"99% fidelity"),(.001,green,"99.9% fidelity")]:
    r=[t for t in read("basis-precision") if float(t["loss"])==loss]
    b.loglog(col("m"),col("one_success"),marker="o",lw=2.2,color=c,label=l)
b.set_xticks([2,4,8,16,32,64],labels=["2","4","8","16","32","64"])
b.minorticks_off()
b.set(xlabel="Number of equal components",ylabel="Sufficient launches for a 99% chance of a flag")
b.legend(loc="upper left",frameon=False,fontsize=10)
b.set_title("Conservative guarantee with an ideal flag",size=12,pad=12)
fig.savefig(ROOT/"basis.png",dpi=180)
