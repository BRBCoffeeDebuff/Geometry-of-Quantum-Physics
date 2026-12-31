import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,green,gray,orange,ROOT,read
style(plt)
q=[t for t in read("armexchange-data") if t["p"]=="0.7" and t["K"]=="1" and t["clock"]=="phase"]
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.5),layout="constrained")
for ax,key,title in [(a,"F","Joint store return"),(b,"both","Energy retained at both sites")]:
    for rule,label,c,ls in [("direct","Direct",green,"-"),("swap","Exchange",orange,"--"),("balanced","Half mixing",blue,"-")]:
        t=[v for v in q if v["rule"]==rule]
        ax.plot([int(v["index"])/16 for v in t],[float(v[key]) for v in t],color=c,lw=2,ls=ls,label=label)
    ax.set(title=title,xlabel="Added phase in units of π",ylabel="Probability per launch",xticks=[0,.5,1,1.5,2])
a.set_ylim(.08,1.06)
b.set_ylim(-.01,.25)
a.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"armexchange.png",dpi=180)
