"""42O. Two test profiles and the reflected overlap of their bounded readings."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.95))
fig.subplots_adjust(left=.078,right=.974,bottom=.18,top=.75,wspace=.34)
fig.text(.04,.91,"A probe that cancels the average tests even very rare jumps",fontsize=16,color=ink,weight="bold")
x=np.linspace(-.8,.8,1201)


def profile(u,k):
    t=x*np.exp(u)
    return (8/3)*np.maximum(0,1-t*t)**1.5*(1 if k==1 else (12*t*t-2)/5)


ax.axhline(0,color=gray,ls=":")
ax.plot(x,profile(.5,1),lw=2,c=blue,label="Wide")
ax.plot(x,profile(1,3),lw=2,c=orange,label="Narrow, zero area")
ax.set_xlabel("Boundary coordinate after mapping")
ax.set_ylabel("Weight applied to the reading")
ax.set_title("The first pair of tests",fontsize=12,pad=14)
ax.legend(loc="upper left",frameon=False,fontsize=9)
rows=[r for r in read("raretails-data") if r["n"]=="64"]
ay.axhline(1,c=gray,ls="--")
for k,label,c,col in [(3,"Random jumps, zero area",orange,"ratio"),
                       (1,"Random jumps, ordinary probe",blue,"ratio"),
                       (3,"Gaussian, zero area",green,"gaussian")]:
    ry=[r for r in rows if r["order"]==str(k)]
    ay.semilogy([int(r["u"]) for r in ry],[float(r[col]) for r in ry],
                lw=2,color=c,label=label,marker="o",ms=4)
ay.set_xlabel("Narrowing parameter   u = log(1 / radius)")
ay.set_ylabel("Normalized reflected inner product")
ay.set_title("Upper limit of one for a positive inner product",fontsize=11.5,pad=14)
ay.legend(frameon=False,fontsize=8.5,loc="upper left")
ay.set_ylim(.002,1.e10)
fig.savefig(ROOT/"raretails.png",dpi=180)
