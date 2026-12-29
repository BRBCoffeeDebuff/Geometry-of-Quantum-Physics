"""The missing energy step and order comparisons across colors."""
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,orange,green,gray
from math import sqrt

style(plt)
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.7,5.05),gridspec_kw={"width_ratios":[1,1.3]})
fig.subplots_adjust(left=.075,right=.975,bottom=.245,top=.755,wspace=.28)
fig.suptitle("When does an ordered scale become a ruler?",x=.025,y=.96,
             ha="left",fontsize=17,weight="bold")
for i,(y,c,label) in enumerate([([0,1,1.7,2.7],orange,"Top only"),
                               ([0,1,2,3],blue,"Repeat")]):
    ax.vlines(i,0,max(y),color=c,lw=1.1)
    for j,v in enumerate(y):
        ax.hlines(v,i-.25,i+.25,lw=2.4,color=c)
        ax.text(i+.29,v,f"{v:g}",color=c,va="center")
    ax.text(i,-.22,label,color=c,ha="center",va="top")
ax.set(xlim=(-.5,1.63),ylim=(-.47,3.15),xticks=[],yticks=range(4),
       ylabel="Energy in reference units")
ax.spines["bottom"].set_visible(False)
ax.set_title("A    Divide the smaller totals too",loc="left",weight="bold",pad=13)
bx.axvline(sqrt(2),color=green,lw=1.8,label="Common action")
bx.axvline(1.47,color=orange,lw=1.8,ls="--",label="Altered")
rows = read("order-data")
caps = ["4","7","8","10","16","64"]
for i,n in enumerate(caps):
    for j,(c,t) in enumerate([(blue,"Two colors"),(gray,"Add double frequency")]):
        row = next(r for r in rows if r["cap"]==n and r["include_double"]==str(j))
        x = [float(row[k]) for k in ("low","high")]
        y = i+.25*(j-.5)
        bx.plot(x,[y]*2,"o-",mfc="white",color=c,lw=2,ms=4,label=t if not i else "")
bx.set(xticks=[1.34,1.38,1.42,1.46,1.50],xlim=(1.32,1.515),ylim=(len(caps)-.45,-.55),yticks=range(len(caps)),yticklabels=caps,
       xlabel="Allowed ratio of one-step energies",ylabel="Largest level tested")
bx.legend(loc="upper center",bbox_to_anchor=(.52,-.24),ncol=2,fontsize=9,frameon=False)
bx.set_title("B    Compare multiples across colors",loc="left",weight="bold",pad=13)
fig.text(.025,.078,"At the top, 1 + 1.7 = 2.7 passes.",fontsize=10,color=gray)
fig.text(.025,.03,"At the next split, 1 + 1 cannot equal 1.7.",fontsize=10,color=gray)
fig.savefig(ROOT/"order.png",dpi=180)
