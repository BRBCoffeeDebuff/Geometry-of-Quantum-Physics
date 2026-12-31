"""31V. A return measurement in few and many time slots."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.85,6.1))
fig.subplots_adjust(left=.084,right=.965,bottom=.235,top=.725,wspace=.27)
fig.text(.04,.92,"Does the rest of the wave keep its phase?",size=16,weight="bold")
fig.text(.04,.846,"All three devices give the same direct timing record. Bring the two late pulses back together and a difference appears.",color=gray)
rows=[r for r in read("tail-controls") if float(r["eta"])==1.][:3]
x=np.arange(3)
for j,(label,key,col) in enumerate((("Untouched","isolated",green),("Sign reversed","inverted",orange),("Time recorded","recorded",blue))):
    t=[100*float(rows[j][k]) for k in ("time1","time2","match")]
    a.bar(x+(j-1)*.235,t,width=.222,color=col,label=label)
a.text(2,1.5,"0",ha="center",size=10,color=orange)
a.set(xlim=(-.55,2.59),ylim=(0,61),xticks=x,xticklabels=["Late 1","Late 2","Recombined"],ylabel="Share of all launches (%)")
a.set_title("Two alternative measurements",loc="left",weight="bold",size=12,pad=15)
a.legend(loc="upper left",fontsize=9.2,frameon=False)
q=np.linspace(.90,1,401)
for d,c in ((2,green),(8,blue),(32,orange)):
    bound=np.maximum(0.,1-d*(1-np.sqrt(q))/2)**2
    b.plot(100*q,100*bound,label=f"{d} slots",lw=2.5,color=c)
b.set(xlim=(90,100),ylim=(0,105),xlabel="Return of the equal superposition (%)",ylabel="Guaranteed return for any input (%)")
b.set_title("What one coherent test guarantees",loc="left",weight="bold",size=12,pad=15)
b.legend(loc="lower right",frameon=False,fontsize=9.1)
b.scatter(99,96.03015,s=38,facecolor=blue,edgecolor="white",zorder=5)
b.annotate("96.03%",(99,96.03),xytext=(96,69),arrowprops=dict(arrowstyle="->",color=blue),color=blue,fontsize=10)
fig.text(.04,.088,"On the left, half the packet comes early. The first two groups are direct readings. The third uses a separate interference experiment.",color=gray,size=10)
fig.text(.04,.044,"On the right, calibrate each late slot perfectly, then test their equal superposition. The same score gives less protection as the number of slots grows.",color=gray,size=10)
fig.savefig(ROOT/"tail.png",dpi=180)
