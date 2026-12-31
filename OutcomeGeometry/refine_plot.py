"""A finer level distinguishes two exactly matched arrays."""
import matplotlib.pyplot as plt
import numpy as np
from common import read, ROOT, style, blue, green, ink, gray, orange
from matplotlib.patches import Rectangle

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.9),gridspec_kw={"width_ratios":[1.15,1]})
fig.subplots_adjust(left=.045,right=.964,top=.775,bottom=.20,wspace=.28)
fig.suptitle("The same four readings can conceal two different finer patterns",
             fontweight="bold",y=.96,fontsize=15)
ax.set_xlim(-.07,4.04)
ax.set_ylim(-.15,3.35)
ax.axis("off")
for y,values,c,title in [(2.35,[1,0,1,0],ink,"Measured at four cells"),
                         (1.24,[0,1,0,0,1,0,0,0],blue,"Resolve the units"),
                         (.13,[.5,.5,0,0,.5,.5,0,0],orange,"Spread each amount across its cell")]:
    w=4/len(values)
    ax.text(0,y+.64,title,fontweight="bold",fontsize=11,color=c)
    for j,value in enumerate(values):
        ax.add_patch(Rectangle((j*w,y),w,.53,facecolor=c if value else "#ecf1f4",
                               edgecolor="white",lw=1.5))
        ax.text((j+.5)*w,y+.265,"½" if value==.5 else str(value),
                color="white" if value else gray,fontsize=12,ha="center",va="center")
    for j in range(1,4):
        ax.plot([j,j],[y-.028,y+.557],color=ink,lw=.8)
h=read("refine-hidden")
x=np.array([int(a["cells"]) for a in h])
y=np.array([float(a["contrast"]) for a in h])
bx.plot(x,y,"o-",color=orange,lw=2,label="Spread within cells")
bx.plot(x,x*0,"o-",color=blue,lw=2,label="Independent units")
bx.set_xscale("log",base=2)
bx.set_xticks(x,x)
bx.set(title="What the next split reveals",xlabel="Original number of cells",
       ylabel="Difference of mean products",ylim=(-.009,.14))
bx.legend(loc="upper right",frameon=False,fontsize=10)
fig.text(.50,.036,"Multiply two child readings. Compare neighbors from the same parent with children from different parents.",
         color=gray,ha="center",fontsize=10)
fig.savefig(ROOT/"refine.png",dpi=180)
