"""41V. The same recorded intensities admit opposite phases and a mixture."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,blue,orange,green,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.8,4.65),gridspec_kw={"width_ratios":[1.05,1.2]})
fig.subplots_adjust(left=.08,right=.975,bottom=.18,top=.77,wspace=.26)
fig.text(.025,.91,"Two brightness records can hide opposite phases",color=ink,weight="bold",size=17)
r=read("blind-pair")
x=np.array([0,1,2,3,4,5.4,6.4,7.4,8.4])
ax,ay=axes
pairs=list(zip(["plus","half","minus"],[blue,green,orange],["Pulse +","Mixture","Pulse −"]))
for j,(case,col,label) in enumerate(pairs):
    y=next(q for q in r if q["case"]==case)
    ax.bar(x+(j-1)*.25,[float(y[k]) for k in list(y)[2:-1]],color=col,width=.235)
ax.set_xticks(x,["1","2","3","4","5","1","2","3","4"])
ax.set_xlabel("Frequency bins                Time bins")
ax.set_title("Every group has equal heights",pad=14)
ax.set_ylabel("Fraction of launches")
ax.set_ylim(0,.36)
t=read("blind-phase")
for case,col,label in pairs:
    ay.plot([float(z["phase"])/np.pi for z in t],[float(z[case]) for z in t],
            color=col,lw=2.5,label=label)
ay.set_xticks([0,.25,.5,.75,1],["0","45°","90°","135°","180°"])
ay.set_xlabel("Phase in the receiver")
ay.set_title("Fraction matching the reference",pad=14)
ay.axvline(.5,color=ink,linestyle=":",lw=1)
ay.legend(ncol=3,loc="upper center",bbox_to_anchor=(.5,1.02),fontsize=10,frameon=False)
ay.set_ylim(-.04,1.21)
ay.set_yticks([0,.25,.5,.75,1])
fig.savefig(ROOT/"blind.png",dpi=180)
