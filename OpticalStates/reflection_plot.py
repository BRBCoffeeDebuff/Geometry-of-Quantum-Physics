"""42M. How to reflect a derivative and a correlation missed by second moments."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.8))
fig.subplots_adjust(left=.076,right=.98,bottom=.18,top=.75,wspace=.32)
fig.text(.04,.91,"What a distance can tell us about a blank",fontsize=17,color=ink,weight="bold")
x=np.linspace(-3,3,601)
ax.axvline(0,color=gray,lw=1)
ax.axhline(0,color=gray,lw=1)
for sign,col,ls in [(1,orange,"--"),(-1,green,"-")]:
    ax.plot(x,sign*np.maximum(0,1-abs(x+1.6)),lw=2.5,color=col,ls=ls)
ax.plot(x,np.maximum(0,1-abs(x-1.6)),lw=2.5,color=blue)
ax.text(1.55,1.1,"Probe",ha="center",color=blue)
ax.text(-1.6,1.1,"Scalar reflection",ha="center",color=orange)
ax.text(-1.55,-1.23,"Derivative reflection",ha="center",color=green)
ax.set_ylim(-1.4,1.4)
ax.set_ylabel("Test weight")
ax.set_xlabel("Auxiliary time")
ax.set_title("Only the reversed sign gives a positive norm",fontsize=11,pad=14)
for model,col,label in [("mixture",orange,"Random scale"),("gaussian",blue,"Fixed scale")]:
    rows=[r for r in read("reflection-cluster") if r["model"]==model]
    ay.loglog([float(r["D"]) for r in rows],[float(r["connected"]) for r in rows],
              marker="o",ms=5,lw=2,color=col,label=label)
ay.set_xticks([3,6,12,24,48,96,192],["3","6","12","24","48","96","192"])
ay.minorticks_off()
ay.set_ylabel("Covariance of cosines")
ay.set_xlabel("Separation in tent half-widths")
ay.legend(frameon=False,loc="lower left")
ay.set_title("Equal noise power can hide shared fluctuations",fontsize=11,pad=14)
fig.savefig(ROOT/"reflection.png",dpi=180)
