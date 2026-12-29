"""Power fractions revealing the hidden three-port correlation."""
from math import sqrt
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from common import ROOT,read,style,blue,orange,ink,green,gray

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.7,5.2),gridspec_kw={"width_ratios":[1,1.08]})
fig.subplots_adjust(left=.025,right=.97,bottom=.22,top=.76,wspace=.22)
fig.suptitle("Equal powers conceal the difference",x=.04,y=.965,ha="left",weight="bold",fontsize=18)
i,j = np.triu_indices(161)
a,b,c = i/160,(j-i)/160,(160-j)/160
x,y = b+c/2,c*sqrt(3)/2
gap = abs(4/9*(a-b)*(b-c)*(a-c))
cmap=LinearSegmentedColormap.from_list("score",["#f7f4ea","#95d8c5",green,ink])
levels=np.linspace(0,.043,25)
r = ax.tricontourf(x,y,gap,levels=levels,cmap=cmap)
ax.plot([0,.5,1,0],[0,sqrt(3)/2,0,0],color=ink,lw=.9)
for xx,yy,l in [(0,-.063,"All in 1"),(1,-.063,"All in 2"),(.5,.935,"All in 3")]:
    ax.text(xx,yy,l,ha="center",va="center",fontsize=10)
ax.scatter([(3-sqrt(3))/6,.5],[0,0],color=[orange,blue],s=54,edgecolors="white",zorder=5)
ax.set_aspect("equal")
ax.set_xlim(-.12,1.12)
ax.set_ylim(-.13,1)
ax.axis("off")
ax.set_title("A    Vary the three input powers",loc="center",weight="bold",pad=13)
bar = fig.colorbar(r,cax=fig.add_axes([.094,.127,.287,.03]),orientation="horizontal",
                   ticks=[0,.01,.02,.03,.04])
bar.ax.tick_params(labelsize=9)
bar.set_label("Absolute difference of signed means",fontsize=10)
p = np.linspace(.5,1,200)
z = 4/9*p*(1-p)*(2*p-1)
bx.plot(p,z,lw=2.6,color=green)
for row in read("scramble-data"):
    if row["case"] in ("equal","chosen","two_thirds","one"):
        px = float(row["a"])
        gap = abs(float(row["contrast"]))
        bx.plot(px,gap,"o",ms=8,color=orange if row["case"]=="chosen" else blue)
bx.text(.787,.0452,"78.87%   /   21.13%",color=orange,ha="center")
bx.text(.513,-.002,"Equal",size=10,color=blue)
bx.set(xlim=(.49,1.01),ylim=(-.004,.050),xlabel="Fraction in the first path",
       ylabel="Difference of signed means")
bx.set_title("B    Leave the third input dark",loc="left",weight="bold",pad=13)
fig.text(.57,.056,"Four relative phases give the exact average.",color=gray,size=10)
fig.savefig(ROOT/"scramble.png",dpi=180)
