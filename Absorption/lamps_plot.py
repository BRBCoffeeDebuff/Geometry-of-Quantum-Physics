"""30L. Identical single-site calibration can hide different coincidence rates."""
from common import ROOT,read,style,ink,blue,green,orange,gray
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.,4.9))
rows=read("lamps-records")
for key,color,label in (("switch",orange,"Shared switch"),("independent",green,"Independent"),
                        ("diagonal",blue,"Phase insensitive")):
    r=[z for z in rows if z["apparatus"]==key and z["p"]=="0.5"]
    a.plot([float(z["phase_pi"]) for z in r],[100*float(z["both"]) for z in r],
           color=color,label=label,lw=2.5)
a.set(xlabel="Phase difference between paths",xticks=[0,.5,1,1.5,2],
      xticklabels=["0","π/2","π","3π/2","2π"],ylim=(-.35,12.3),xlim=(0,2),
      ylabel="Both lamps per 100 launches")
a.set_title("Same local tests, different joint records",fontweight="bold",loc="left",pad=12)
a.legend(loc="upper center",frameon=False,fontsize=10,ncol=2)
data=[]
for tag,phase in (("signal","0"),("signal","1"),("vacuum","0"),("two","0")):
    data.append(next(z for z in rows if z["apparatus"]=="auxiliary" and z["probe"]==tag
                     and z["phase_pi"]==phase and z["p"] in ("0.5","")))
prev=np.zeros(4)
for key,col,lab,fg in (("neither","#d8e5ec","Neither",ink),("A_only",blue,"A only","white"),
                       ("B_only",green,"B only","white"),("both",orange,"Both","white")):
    y=np.array([float(z[key]) for z in data])*100
    b.barh(range(4),y,left=prev,height=.58,label=lab,color=col)
    for i,w in enumerate(y):
        if w>1:
            b.text(prev[i]+w/2,i,f"{w:.0f}",ha="center",va="center",color=fg,fontweight="bold")
    prev+=y
b.set(yticks=range(4),yticklabels=["Plus","Minus","Vacuum","One in each"],xlim=(0,100),
      xlabel="Records per 100 launches",ylim=(3.55,-1.15))
b.set_title("With a shared auxiliary excitation",fontweight="bold",loc="left",pad=12)
b.legend(loc="upper center",frameon=False,ncol=4,fontsize=9,columnspacing=1,handlelength=1.25)
fig.subplots_adjust(wspace=.305,left=.069,right=.978,top=.86,bottom=.16)
fig.savefig(ROOT/"lamps.png",dpi=180)
