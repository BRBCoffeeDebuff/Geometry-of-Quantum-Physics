"""38W. Joint records at identical optical preparation and pulse area."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,green,orange,gray,ink,ROOT

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.6,5.2),gridspec_kw={'width_ratios':[1,1.15]})
fig.subplots_adjust(top=.705,bottom=.23,left=.078,right=.975,wspace=.29)
fig.text(.035,.91,"One step on each ring can still mean two steps",weight="bold",fontsize=18)
fig.text(.035,.842,"Two incident excitations, equal links, the same pulse. Only the energy of joint motion changes.",color=gray)
a=[v for v in read("rings-data") if v["n"]=="2" and float(v["g"])==1/64]
bottom=np.zeros(3)
for key,label,col in [('both','Both',orange),('single','One',green),('blank','Neither',blue),('other','Other','#d5e0e1')]:
    y=np.array([float(v[key]) for v in a])
    ax.bar(range(3),y,bottom=bottom,color=col,width=.65,label=label)
    for i,w in enumerate(y):
        if w>.07:
            ax.text(i,bottom[i]+w/2,f"{100*w:.1f}%",ha="center",va="center",
                    color=ink if key=='other' else 'white',weight="bold",fontsize=10)
    bottom+=y
ax.set(xticks=range(3),xticklabels=["Independent","Half shared","Total only"],ylabel="Probability",ylim=(0,1.01))
ax.legend(loc="lower left",bbox_to_anchor=(-.02,1),ncol=4,frameon=False,handlelength=1,handletextpad=.35,columnspacing=1,fontsize=10)
for g,col in [(1/16,blue),(1/64,orange)]:
    r=[v for v in read("rings-scan") if float(v["g"])==g and float(v["eta"])>0]
    bx.semilogx([float(v['eta']) for v in r],[float(v['both']) for v in r],
                "o-",lw=1.6,ms=3.8,color=col,label=f"Strength 1/{int(1/g)}")
bx.set(xlabel="Weight η on total momentum squared",ylabel="Probability both take one step",ylim=(0,1.01))
bx.legend(loc="lower left",bbox_to_anchor=(0,1),frameon=False,ncol=2,fontsize=10)
bx.text(.048,.65,"Weaker, longer pulses\nresolve smaller changes\nin the joint energy.",color=ink,fontsize=10)
fig.text(.035,.048,"Calculated, no trials.  ‘Other’ includes opposite motion, which costs nothing when only total momentum sets the energy.",color=gray,fontsize=10)
fig.savefig(ROOT/"rings.png",dpi=180)
