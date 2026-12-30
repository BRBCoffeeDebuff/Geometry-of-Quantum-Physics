"""46J. A clock for fractions of a known energy budget."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,gray,green,blue,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.6))
x=np.linspace(0,1,301)
a.axvspan(.25,.75,color=green,alpha=.075)
for k,lab,col,ls in [(1,"One turn",blue,"-"),(2,"Two turns",orange,"--")]:
    a.plot(x,100*np.sin(k*np.pi*x)**2,lw=2.4,c=col,ls=ls,label=lab)
a.annotate("Misses a half",xy=(.5,0),xytext=(.5,23),ha="center",
           arrowprops=dict(arrowstyle="->",color=gray),color=gray)
a.set(xlim=(0,1),ylim=(0,128),xlabel="Meter energy as a fraction of the input",ylabel="Clock response (%)")
a.set_title("One turn exposes every interior value",loc="left",weight="bold",fontsize=12)
a.legend(frameon=False,ncol=2,fontsize=10,loc="upper center")
d=[r for r in read('oneclock-data') if float(r['delta'])==.25]
u=[float(r['cycles']) for r in d]
for k,c,lab in [('null',gray,'Endpoint deposits'),('alternative',green,'20% at quarter points')]:
    b.plot(u,[100*float(i[k]) for i in d],label=lab,c=c,lw=2.5)
b.plot(u,[100*float(i['contrast']) for i in d],label="Gap",c=blue,ls="--",lw=2)
b.scatter([5.272464286611/(2*np.pi),1],[11.25,10],c=blue,s=35,clip_on=False)
b.annotate("Widest gap",xy=(.839,11.25),xytext=(.69,47),
           arrowprops=dict(arrowstyle="->",color=gray),ha="center",c=gray)
b.set(xlim=(0,1),ylim=(-2,106),xlabel="Clock setting in cycles",ylabel="Clock response or gap (%)")
b.set_title("The widest gap comes before a full turn",loc="left",weight="bold",fontsize=12)
b.legend(frameon=False,fontsize=9.5,loc="upper right")
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"oneclock.png",dpi=180)
