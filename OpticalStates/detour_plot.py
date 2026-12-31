"""Compare a demonstrated exchange with rigorous cost and fidelity bounds."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,orange,green,ink,gray
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,4.55))
fig.subplots_adjust(left=.079,bottom=.18,top=.75,right=.97,wspace=.32)
fig.text(.025,.91,"The closest starting state loses the race",fontsize=19,weight="bold")
T=read("detour-test")[0]
get=lambda k:float(T[k])
a.set_title("Cost of reaching certainty",loc="left",fontsize=13,pad=14)
for j,(h,title,num,c) in enumerate([(get("unrestricted"),"Closest, unrestricted","0.8411",gray),
                               (get("swap"),"One promotion, pairwise","0.9553",green),
                               (get("closest_bound"),"Closest, pairwise","at least 1.16357",orange)]):
    a.barh(2-j,h,height=.31,color=c)
    a.text(.024,2-j+.27,title,ha="left",va="center")
    a.text(h-.025,2-j,num,color="white",weight="bold",va="center",ha="right")
a.set(xlim=(0,1.25),ylim=(-.33,2.57),yticks=[],xlabel="Integrated spectral half-width / ℏ")
a.spines["left"].set_visible(False)
b.set_title("At the same time budget",loc="left",fontsize=13,pad=14)
d=read("detour-data")
x=np.array([float(s["cost"]) for s in d])
sel=x<=get("swap")+1.e-10
for key,c,ls,label in [("swap",green,"-","One promotion"),
                        ("closest_cap",orange,"--","Closest, upper bound")]:
    y=np.array([float(s[key]) for s in d])
    b.plot(x[sel],y[sel],c=c,lw=2.6,ls=ls,label=label)
    b.scatter(x[sel][-1],y[sel][-1],c=c,s=40,zorder=4)
b.set(xlabel="Integrated spectral half-width / ℏ",ylabel="Target probability",
      xlim=(.56,.98),ylim=(.844,1.009),yticks=[.85,.9,.95,1.])
b.legend(loc="lower right",frameon=False,fontsize=10)
b.text(.695,.988,"Pairwise controls",color=ink)
fig.savefig(ROOT/"detour.png",dpi=180)
