"""45V. The two probe vectors, and the observed four-route limit."""
import matplotlib.pyplot as plt
import numpy as np
from common import style,ROOT,blue,orange,green,gray,ink
from matchcost import roof
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.8),gridspec_kw={"width_ratios":[1,1.32]})
w=1/np.sqrt(2)
t=np.linspace(0,np.pi/2,151)
a.plot(np.cos(t),np.sin(t),ls="--",c=gray,lw=1.25)
a.plot([0,w],[0,w],c=blue,lw=1.65)
a.plot([w,1],[w,1],c=orange,lw=3.5)
for x,y,c in [(1,1,orange),(w,w,blue),(0,1,green),(1,0,green)]:
    a.scatter(x,y,c=c,s=60,zorder=4,edgecolor="white")
a.text(.04,1.006,"Right only",color=green)
a.text(.72,.044,"Left only",color=green)
a.text(.75,1.072,"Full pair",color=orange)
a.text(.06,.709,"Balanced pair",color=blue)
a.plot([.48,.66],[.722,w],color=blue,lw=1.3)
a.text(.824,.529,"Gap²\n≈ 0.172",color=orange,fontsize=10)
a.annotate("",xy=(.87,.87),xytext=(.968,.63),arrowprops=dict(arrowstyle="->",color=orange))
a.set(xlim=(-.035,1.19),ylim=(-.035,1.16),aspect="equal",xlabel="Left field amplitude",ylabel="Right field amplitude")
a.set_title("Distance between wave pairs",loc="left",fontsize=12.4,weight="bold")
r=np.linspace(0,.55,300)
for c,col in [(0.,blue),(.00336,green),(.033,gray)]:
    b.plot(r,[(1+roof(c,m))/2 for m in r],c=col,label=f"{100*c:g}% doubles",lw=2.2)
b.scatter([.19170069],[.80163968],c=orange,s=55,zorder=4)
b.text(.025,.858,"Photon with 1% pairs",color=orange)
b.plot([.175,.1917],[.835,.81],lw=1.15,c=orange)
b.legend(loc="lower right",frameon=False,fontsize=10)
b.set(xlim=(0,.55),ylim=(.48,.98),xlabel="Monitor click rate",ylabel="Upper bound on mean full rate")
b.set_title("What the monitor can rule out",loc="left",fontsize=12.4,weight="bold")
b.grid(alpha=.16)
fig.tight_layout(pad=1.25,w_pad=2.4)
fig.savefig(ROOT/"matchcost.png",dpi=180)
