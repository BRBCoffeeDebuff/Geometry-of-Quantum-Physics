"""Read out the trade between optical blurring and false activity."""
import matplotlib.pyplot as plt
import numpy as np
from noise import field,score
from common import ROOT,style,ink,blue,orange,green,gray

style(plt)
fig,ax = plt.subplots(figsize=(9,4.9))
fig.subplots_adjust(top=.72,bottom=.20,left=.10,right=.97)
x = np.linspace(0,.12,501)
for d,c in ((1,blue),(64,green)):
    y = [score(s,d)[2] for s in x]
    ax.plot(x,y,lw=2.7,c=c,label=f"Counter, {d} mode"+("s" if d>1 else ""))
    ax.scatter([.025],[score(.025,d)[2]],s=60,c=c,zorder=5,ec="white")
ax.plot(x,[field(s)[1] for s in x],lw=2.7,c=orange,label="Field ceiling")
ax.scatter([.025],[field(.025)[1]],s=60,c=orange,zorder=5,ec="white")
ax.axvline(.025,c=gray,ls=":",lw=1.3)
ax.set(xlim=(0,.12),ylim=(-1.03,1.05),ylabel="Mean score per launch",
       xlabel="Added amplitude noise per quadrature (standard deviation)")
ax.legend(frameon=False,ncol=3,loc="lower left",bbox_to_anchor=(0,1.005))
ax.grid(axis="y",alpha=.17)
fig.text(.07,.92,"Noise blurs the tag and can fire the lamps",weight="bold",size=17)
fig.text(.07,.84,"Four stations, every launch counted. Dots mark the chosen noise level.",c=gray)
fig.savefig(ROOT/"noise.png",dpi=180)
