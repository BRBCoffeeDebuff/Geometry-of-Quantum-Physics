"""45J. Which error survives the swap?"""
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.5))
for ax,loss,lim,title in [(a,.2,8,"Matched around 80% efficiency"),(b,.9,65,"Matched around 10% efficiency")]:
    r=[q for q in read("swapped-blocks") if float(q["a"])==loss and int(q["n"])<=lim
       and float(q["h"]) in (.05,.04)]
    for key,c,t in (("direct",orange,"Fixed assignment"),("swap",blue,"Swap, any two inputs"),
                    ("one_input",green,"Swap, one populated input")):
        ax.plot([int(q["n"]) for q in r],[100*float(q[key]) for q in r],
                color=c,lw=2.3,label=t,marker="o" if loss==.2 else None,
                linestyle="--" if key=="one_input" else "-")
    ax.set(xlabel="Incident photon number",ylabel="Blank probability span (percentage points)")
    ax.grid(alpha=.15)
    ax.set_title(title,loc="left",fontsize=13,weight="bold")
a.set_yscale("symlog",linthresh=.1)
a.set_yticks([0,.1,1,10],labels=["0","0.1","1","10"])
a.legend(frameon=False,fontsize=9,loc="upper right")
b.text(22,26,"Higher numbers matter",color=orange)
fig.tight_layout(pad=1.2,w_pad=2)
fig.savefig(ROOT/"swapped.png",dpi=180)
