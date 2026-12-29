"""38V. Show the signed area and a two-brightness ambiguity."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,green,orange,gray,ink,ROOT

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.5,4.9))
fig.subplots_adjust(top=.77,bottom=.22,left=.06,right=.97,wspace=.31)
fig.text(.04,.92,"What can two holograms tell us?",fontsize=19,weight="bold")
fig.text(.04,.85,"Calculated complex mean field after a step, scaled by the incident amplitude. Missed steps contribute zero.",color=gray)
pts=[complex(float(v["real"]),float(v["imag"]))*np.exp(.42j) for v in read("fringe-data")
     if v["model"]=="rotor" and float(v["mean"]) in (1.,6.)]
a,b=pts
q=np.array([0,b,a+b,a])
ax.fill(q.real,q.imag,color=green,alpha=.15)
ax.plot([b.real,(a+b).real,a.real],[b.imag,(a+b).imag,a.imag],ls="--",lw=1,color=gray)
for v,t,color,offset in [(a,"Mean 1",blue,(-.19,.04)),(b,"Mean 6",green,(.01,-.075))]:
    ax.annotate("",xy=(v.real,v.imag),xytext=(0,0),arrowprops=dict(arrowstyle="-|>",lw=3,color=color))
    ax.text(v.real+offset[0],v.imag+offset[1],t,weight="bold",color=color)
ax.text(.05,.675,"Angle difference   10.85°",weight="bold")
ax.text(.05,.575,"Enclosed area   0.0820")
ax.text(.56,.025,"A common delay rotates\nboth arrows together.",color=gray)
ax.set(xlim=(-.025,1.33),ylim=(-.04,.79),aspect='equal')
ax.axis('off')
r=read("fringe-hidden")[::2]
x=np.array([float(v["mean"]) for v in r])
for key,label,color in [("plus_imag","Absorber A",blue),("minus_imag","Absorber B",orange)]:
    y=[float(v[key]) for v in r]
    bx.plot(x,y,"o-",lw=1.5,label=label,color=color)
bx.scatter([1,6],[0,0],s=150,facecolors="none",edgecolors=green,lw=2)
bx.axhline(0,lw=.75,color=gray,alpha=.6)
bx.set(xlabel="Mean incident photon number",ylabel="Out-of-phase component",xticks=[1,2,4,6,8,10],
       ylim=(-.055,.055))
bx.legend(frameon=False,loc="upper right",fontsize=10)
fig.text(.04,.045,"Left    A phase effect in the ring calculation.       Right    A different pair of absorbers agrees at 1 and 6. Other brightnesses expose it.",color=gray,fontsize=10)
fig.savefig(ROOT/"fringe.png",dpi=180)
