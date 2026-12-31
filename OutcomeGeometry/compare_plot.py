"""What the sheet and weak tap do and do not measure."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,green,ink,gray

style(plt)
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.8,4.85))
fig.subplots_adjust(left=.08,right=.97,bottom=.2,top=.76,wspace=.28)
fig.suptitle("Does the time drawing measure the size of a transfer?",
             x=.025,y=.96,ha="left",fontsize=17,weight="bold")
t = np.linspace(0,np.pi,401)
a,b = (1-np.cos(t))/2,(1-np.cos(2*t))/2
ax.plot(t,a+b,lw=2.5,color=blue,label="Sheet action / reference scale")
ax.plot(t,a+.5*b,lw=2.5,color=orange,label="Doubled payment or half efficiency")
for key,c in [("coherent",blue),("half_efficiency",orange)]:
    r = [v for v in read("compare-data") if v["model"]==key]
    ax.scatter([float(v["delay"]) for v in r],[float(v["slope"]) for v in r],
               s=47,zorder=3,edgecolor=c,color="white",lw=2)
ax.set_title("A    Delay and compare two colors",loc="left",weight="bold",pad=13)
ax.set(xlim=(-.06,np.pi+.06),ylim=(-.06,2.18),xlabel="Delay in time units",
       ylabel="Weak-tap slope",xticks=np.pi*np.arange(5)/4,
       xticklabels=["0","π/4","π/2","3π/4","π"])
ax.legend(loc="upper left",frameon=False,fontsize=9,borderaxespad=.2)
q = np.linspace(0,1,201)
for y,c,lab in [(1-(1-.5*q)*(1-q),green,"One of each"),
                (1-np.exp(-1.5*q),blue,"Coherent"),
                (1-1/((1+.5*q)*(1+q)),gray,"Thermal"),
                (.5*(1-((1-.5*q)*(1-q))**2),orange,"Correlated")]:
    bx.plot(q,y,lw=2.3,color=c)
    bx.text(1.02,y[-1],lab,va="center",color=c,size=10)
bx.set(xlim=(0,1.39),ylim=(-.025,1.08),xticks=np.arange(6)/5,
       xlabel="Fraction sent to the monitor",ylabel="Probability of a positive reading")
bx.set_title("B    Same slope, different records",loc="left",weight="bold",pad=13)
fig.text(.03,.037,"Circles in A are calculated from optical amplitudes. B uses delay π/2. Each curve starts with slope 1.5.",
         color=gray,fontsize=10)
fig.savefig(ROOT/"compare.png",dpi=180)
