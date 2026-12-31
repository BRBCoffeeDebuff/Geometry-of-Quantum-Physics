"""An exact symmetry and exact infinitesimal calibration leave room to bend."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.35,5.5))
fig.subplots_adjust(left=.075,right=.963,top=.71,bottom=.18,wspace=.30)
fig.text(.042,.91,"The same time surface supports two different responses",weight="bold",size=16.2)
fig.text(.042,.824,"Both respect every Doppler rescaling and every local distance. Only one reaches the wave energy.",color=gray)
r=read("bend-scan")
col=lambda k:np.array([float(v[k]) for v in r])
x=col("r")
a.plot(x,col("ordinary"),color=blue,lw=2.4,label="Straight")
a.plot(x,col("p"),color=orange,lw=2.4,label="Curved")
a.scatter([1,1],[col(k)[99] for k in ("ordinary","p")],color=[blue,orange],s=38)
a.set(xlim=(0,2),ylim=(0,1.05),xlabel="Pulse amplitude",ylabel="Vacuum match probability")
a.set_title("Finite changes expose the bend",pad=12,size=12)
a.legend(frameon=False,fontsize=10)
r=read("bend-data")
x=col("r")[::2]
b.axhline(1,color=blue,lw=2.2,label="Energy ceiling")
b.plot(x,(col("E")/col("ceiling"))[::2],lw=2,marker="o",ms=6,color=orange,label="Original frequencies")
b.scatter(x,(col("E")/col("ceiling"))[1::2],s=120,lw=1.5,edgecolor=green,facecolor="none",label="Tripled frequencies",zorder=3)
b.set(xlim=(.1,2.15),ylim=(.60,1.04),xticks=[.25,.5,1,1.5,2],xlabel="Pulse amplitude",ylabel="Mean energy divided by wave energy")
b.set_title("The relative shortfall survives rescaling",pad=12,size=12)
b.legend(frameon=False,loc="lower left",fontsize=10)
fig.savefig(ROOT/"bend.png",dpi=180)
