"""47F. The optimum between zero and strong correlation."""
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,ROOT,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.35))
p=read('softnoise-path')
m=read('softnoise-data')[0]
x=[-float(r['rho']) for r in p]
for ax in [a,b]:
    for key,c,l in [('saved',blue,'Signal saving'),('prep',orange,'Preparation cost'),('net',green,'Net saving')]:
        ax.plot(x,[float(r[key]) for r in p],c=c,label=l,lw=2.4)
    ax.axhline(0,c=gray,lw=.8)
    ax.scatter(-float(m['rho']),float(m['saved']),color=green,zorder=4)
    ax.set_xlabel("Magnitude of anticorrelation")
a.set(ylabel=r"Energy / $k_{\rm B}\Theta$",xlim=(0,.5))
a.set_title("Strong correlations cost too much",weight="bold",loc="left",fontsize=12)
b.set(xlim=(0,.185),ylim=(-.015,.079))
b.set_title("A small adjustment pays for itself",weight="bold",loc="left",fontsize=12)
b.annotate("Best saving  0.0172",xy=(-float(m['rho']),float(m['saved'])),xytext=(.063,-.010),
           color=green,fontsize=10,arrowprops=dict(arrowstyle="->",color=green))
a.legend(frameon=False,loc="upper left",fontsize=9)
fig.tight_layout(pad=1.5)
fig.savefig(ROOT/"softnoise.png",dpi=180)
