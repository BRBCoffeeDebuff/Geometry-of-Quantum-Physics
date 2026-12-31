"""42N. The two-window test for positivity."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.9))
fig.subplots_adjust(left=.073,right=.974,bottom=.18,top=.75,wspace=.3)
fig.text(.04,.91,"Same power and symmetries, different test of positive length",fontsize=16,color=ink,weight="bold")
x=np.linspace(-1.15,1.15,1500)
for u,c in [(.5,blue),(2.,orange)]:
    h=np.maximum(0,1-(x*np.exp(u))**2)**1.5
    ax.plot(x,h,lw=2,color=c)
    ax.fill_between(x,0,h,alpha=.12,color=c)
ax.axvline(-1,c=gray,ls=":")
ax.axvline(1,c=gray,ls=":")
ax.set_xlabel("Coordinate after mapping the window to (−1, 1)")
ax.set_ylabel("Probe shape, scaled to equal peak")
ax.set_ylim(0,1.12)
ax.set_title("Compare a wide probe and a narrow probe",fontsize=11.5,pad=14)
ay.axhline(1,c=gray,ls="--")
ay.set_ylim(.967,1.385)
ay.axhspan(1,1.4,color="#fff2ed")
ay.text(1.1,1.33,"Impossible for a positive inner product",color=orange,fontsize=10)
for label,name,col in [("rate_1","Poisson, rate 1",orange),("rate_10","Poisson, rate 10",green),
                       ("gaussian","Gaussian",blue)]:
    seq=[v for v in read("bulknoise-data") if v["model"]==label]
    ay.plot([float(v["u"]) for v in seq],[float(v["normalized"]) for v in seq],
            lw=2,c=col,label=name,marker="o",ms=4)
ay.set_xlabel("Narrowing parameter   u = log(1 / radius)")
ay.set_ylabel("Reflected inner product / product of lengths")
ay.legend(frameon=False,fontsize=9,loc="upper left",bbox_to_anchor=(0,.83))
ay.set_title("The quantum bound fails for both Poisson rates",fontsize=11.5,pad=14)
fig.savefig(ROOT/"bulknoise.png",dpi=180)
