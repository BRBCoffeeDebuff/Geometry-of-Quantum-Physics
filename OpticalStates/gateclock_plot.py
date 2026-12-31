import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.7,4.3),layout="constrained")
r=[z for z in read("gateclock-data") if z["name"]=="nine tones"]
for ax,k,title in zip(axes,["middle","second"],["Matching the original time gate","Testing a second time gate"]):
    ax.axhline(float(r[0][k]),color=green,ls="--",lw=1.5,label="Pure nine-tone wave")
    a=[z for z in r if z["model"]=="uniform coupling"]
    ax.semilogx([int(z["levels"]) for z in a],[float(z[k]) for z in a],"o-",ms=4,base=2,
                 color=blue,label="Same coupling at every level")
    a=[z for z in r if z["model"]=="variable coupling"]
    ax.scatter([int(z["levels"]) for z in a],[float(z[k]) for z in a],color=orange,
               marker="D",s=38,zorder=5,label="Energy-dependent examples")
    ax.set_xticks([1,2,3,4,8,16,32,64],[1,2,3,4,8,16,32,64])
    ax.set(title=title,xlabel="Consecutive occupied drive levels",ylabel="Accepted fraction of all light",ylim=(.235,.33))
axes[1].legend(frameon=False,fontsize=9,loc="upper right")
fig.savefig(ROOT/"gateclock.png",dpi=180)
