"""45X. Positive signed returns distinguish the filter models."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,blue,green,orange,gray
from onesign import cap
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.55))
x=np.linspace(0,1,251)
a.axhspan(-.077,0,color=orange,alpha=.08)
a.axhline(0,c=gray,lw=1.)
a.plot(x,(.25-.75*x)**2,color=blue,lw=2.3,label="Two paths")
a.plot(x,.005+.4455*x*x-np.sqrt(.196218*.5)*x,color=orange,lw=2.3,label="Repeatable model")
a.scatter([1/3,1/3],[0.,-.049907854],s=49,color=[blue,orange],zorder=4)
a.text(.49,-.052,"Impossible probability",fontsize=10,color=orange)
a.set(xlabel="Magnitude on the reversed branch",ylabel="Required return per input",xlim=(0,1),ylim=(-.078,.278))
a.legend(frameon=False,fontsize=10,loc="upper left")
a.set_title("What reversal with attenuation would require",loc="left",weight="bold",fontsize=11.8)
c=.00336
m=np.linspace(0,.55,211)
for t,col in [(1.,gray),(3.,green),(7.25,blue)]:
    b.plot(m,[(1+cap(c,z,t))/2 for z in m],label=f"Ratio {t:g}",color=col,lw=2.2)
b.scatter(.19174,.8,s=54,c=orange,zorder=5)
b.text(.018,.817,"Photon reference",fontsize=10,color=orange)
b.annotate("",xy=(.19,.802),xytext=(.17,.816),arrowprops=dict(arrowstyle="->",color=orange))
b.set(xlabel="Monitor rate",ylabel="Full rate ceiling",xlim=(0,.55),ylim=(.53,.924))
b.set_title("A single setting limits the full rate",loc="left",weight="bold",fontsize=12)
b.legend(frameon=False,fontsize=9.5,loc="lower right")
for ax in (a,b):
    ax.grid(alpha=.14)
fig.tight_layout(pad=1.3,w_pad=2.1)
fig.savefig(ROOT/"onesign.png",dpi=180)
