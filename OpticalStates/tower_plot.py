"""Connected steps, disconnected pairs and a false positive."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,gray,orange,green,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.55))
fig.subplots_adjust(left=.04,right=.97,bottom=.20,top=.77,wspace=.32)
fig.text(.04,.91,"Do two equal steps actually join?",fontsize=18,weight="bold",color=ink)
a.axis('off')
a.set(xlim=(-.1,4.3),ylim=(-.38,2.65))
for x,levels,color in [(.67,[0,1,2],green),(2.42,[0,1],blue),(3.62,[1,2],blue)]:
    for y in levels:
        a.plot([x-.43,x+.43],[y,y],lw=3,color=color)
    for y in levels[:-1]:
        a.annotate('',(x,y+.91),(x,y+.10),arrowprops=dict(arrowstyle='-|>',lw=2,color=color))
        a.text(x+.14,y+.5,r"$\Delta$",color=color,va='center')
for x,txt,ans,color in [(.67,"One shared level","Chain",green),(3.02,"Distinct middle states","Separate pairs",blue)]:
    a.text(x,2.37,txt,ha='center',weight='bold',color=color)
    a.text(x,-.37,ans,ha='center',color=color)
a.text(.47,-.19,"A two-copy signal can agree in both cases.",transform=a.transAxes,ha='center',fontsize=10,color=gray)
c=read("tower-controller")
target=float(read("tower-data")[1]["value"])
r=np.linspace(0,1,201)
b.set_title("A phase source can fake the signal",pad=11,fontsize=12,weight="bold",color=ink)
b.plot(r,50*r*r/64,color=orange,lw=2.4)
b.scatter([float(z['r']) for z in c],[50*float(z['W']) for z in c],color=orange,s=24)
b.axhline(50*target,ls='--',lw=1.8,color=green)
b.text(.02,.572,"Target chain",color=green,weight='bold')
b.text(.055,.32,"Gaps 1 and 2",color=orange,weight='bold')
b.set(xlim=(0,1.03),ylim=(-.02,.85),xlabel="Phase coherence of the controller",ylabel="Excess over 50% (percentage points)")
fig.savefig(ROOT/"tower.png",dpi=180)
