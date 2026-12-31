"""39M. Same energy, different order, different action."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.4,5.7))
fig.subplots_adjust(top=.72,bottom=.23,left=.076,right=.971,wspace=.28)
fig.text(.035,.912,"The same two levels work better in one order",fontsize=19,weight="bold")
fig.text(.036,.84,"Both returns cancel the initial pulse and spend exactly the same energy. Start with the stronger return to reduce action.",color=gray)
flat,early,late=read("afford-data")
z=read("afford-pulse")
ax.stairs([float(r["power_normalized"]) for r in z],np.arange(129)/128,
          color=green,lw=2,baseline=None,label="128 adjustable levels")
for row,color,pattern,name in [(early,blue,"-","Strong first"),(late,orange,"--","Strong last")]:
    ax.stairs([float(row[key]) for key in ("first","second")],[0,float(row["switch"]),1],
              color=color,lw=2.2,ls=pattern,baseline=None,label=name)
ax.set(xlim=(-.035,1.035),ylim=(-3.5,-.2),xticks=[0,.25,.5,.75,1],
       xlabel="Time since the end of the positive pulse",ylabel="Signed return field in input units")
ax.set_title("A return lasting one pulse width",weight="bold",fontsize=12,pad=12)
ax.legend(frameon=False,loc="lower center",fontsize=10)
data=read("afford-profile")
x,y=([float(r[label]) for r in data] for label in ("B","action"))
bx.plot(x,y,color=green,lw=2.5)
for row,x0,col,yoff,name in [(flat,2,gray,.007,"Flat   0.883"),(early,2.25,blue,.012,"Strong first   0.805"),(late,2.25,orange,-.006,"Strong last   0.975")]:
    a=float(row["action"])
    bx.scatter([x0],[a],color=col,s=62,edgecolor="white",zorder=4)
    bx.text(x0+.089,a+yoff,name,color=col,weight="bold",fontsize=10)
bx.scatter([2.25],[.78745],s=62,edgecolors="white",color=green,zorder=5)
bx.axvline(2.25,color=gray,ls=":",lw=.9,zorder=-1)
bx.text(2.69,.777,"128 levels",color=green,weight="bold",fontsize=10)
bx.set(xlim=(1.92,4.),ylim=(.725,1.),xticks=[2,2.25,2.75,3.25,3.75],xlabel="Total energy budget",ylabel="Action of the whole waveform")
bx.set_title("What the energy buys",weight="bold",fontsize=12,pad=12)
fig.text(.036,.056,"At a total energy budget of 2.25, even an arbitrary continuous-time return cannot lower the action below 0.78732. Normalized model units.",color=gray,fontsize=10.1)
fig.savefig(ROOT/"afford.png",dpi=180)
