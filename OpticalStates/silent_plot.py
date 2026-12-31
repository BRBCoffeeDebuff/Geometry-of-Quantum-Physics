"""The cost of extracting a usable single unit using only threshold reports."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.3))
fig.subplots_adjust(left=.086,right=.963,top=.74,bottom=.21,wspace=.34)
fig.suptitle("The price of using only quiet and click",x=.027,y=.962,ha="left",weight="bold",fontsize=17)
x=np.linspace(0,.027,401)
a.axhline(0,c=gray,lw=1)
a.axhspan(-.66,0,color=orange,alpha=.085)
for eta,c in [(1,blue),(.99,green),(.98,orange)]:
    y=eta**2*x**2*(-.005+.39*(1-eta)+.195*eta*x)
    a.plot(100*x,y*1e6,lw=2.4,c=c,label=f"{eta:.0%}")
a.set(xlim=(0,2.7),ylim=(-.66,4.2),xlabel="Power sent to each tap (%)",ylabel="Predicted events per million")
a.legend(frameon=False,ncol=1,title="Efficiency",loc="upper left",fontsize=10)
a.text(.84,-.54,"Impossible",ha="right",color=orange,fontsize=10)
a.set_title("A    A false state can escape detection",loc="left",weight="bold",pad=13)
for k,c in [(2,blue),(3,orange)]:
    r=[s for s in read('silent-source') if s['source']=='gap' and int(s['k'])==k and s['retained']==s['weak_tap']]
    b.loglog([float(s["success"]) for s in r],[100*(1-float(s["one"])) for s in r],
             c=c,marker="o",lw=2,label=f"Starts at {k}")
b.set(xlabel="Chance of passing the preparation test",ylabel="Output other than one unit (%)",ylim=(.005,70))
b.set_title("B    Cleaner signals become rarer",loc="left",weight="bold",pad=13)
b.legend(frameon=False,loc="upper left",fontsize=10)
b.grid(which="major",alpha=.17)
fig.text(.028,.043,"A uses the rejected cloud from the last study. B uses ordinary quantum sources and ideal on/off detection. Both axes in B use log scales.",fontsize=10,color=gray)
fig.savefig(ROOT/"silent.png",dpi=180)
