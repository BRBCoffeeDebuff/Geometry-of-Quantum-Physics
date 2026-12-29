"""Equal input scans can separate under loss in the presence of an unresolved pulse."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,blue,orange,green,gray
from attenuate import curves

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,5.05))
fig.subplots_adjust(left=.078,right=.969,top=.745,bottom=.21,wspace=.22)
fig.suptitle("Can half the light reveal a hidden difference?",x=.029,y=.962,ha="left",weight="bold",fontsize=17)
z=np.linspace(-3.2,5.2,501)
for ax,t,name in [(a,1,"A    Before the attenuator"),(b,.5,"B    After one half-power pass")]:
    y,r=curves(z,t,.3)
    v,w=curves(z-2*np.sqrt(t),t,.3)
    ax.plot(z,(y+.7*w)/1.7,color=blue,lw=2.9,label="First mixture")
    ax.plot(z,(v+.7*r)/1.7,color=orange,lw=2.3,ls="--",label="Exchanged mixture")
    ax.set(xlabel="Real reference amplitude",ylim=(-.01,.416),xlim=(-3.2,5.2))
    ax.set_title(name,loc="left",weight="bold",pad=12)
    ax.grid(alpha=.16)
a.set_ylabel("Quiet probability")
a.legend(frameon=False,loc="upper center",ncol=2,fontsize=10)
a.text(1,.285,"The curves agree everywhere",ha="center",color=green)
b.vlines(0,.278912,.32223,color=gray,lw=2)
b.annotate("4.33 percentage points",xy=(0,.304),xytext=(.22,.376),ha="center",color=green,
           arrowprops=dict(arrowstyle="->",color=gray),fontsize=10)
fig.text(.029,.04,"A second pulse shape can trigger the receiver but cannot be displaced by the reference. Both calculations use ordinary quantum optics.",fontsize=10,color=gray)
fig.savefig(ROOT/"attenuate.png",dpi=180)
