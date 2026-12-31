"""How rotating the probe detects the hidden links."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange,ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.9))
fig.subplots_adjust(left=.088,right=.975,top=.78,bottom=.17,wspace=.30)
fig.text(.05,.914,"A rotating probe can find the extra levels",fontsize=17,weight="bold")
a.set_title("Turn the probe in the lowering direction",loc="left",fontsize=12,pad=14)
rows=read("dark-data")
r=np.linspace(0.,1.5,201)
u=r*r
a.plot(r,np.zeros(len(r)),color=blue,lw=2,label="Ordinary oscillator")
a.plot(r,u*u*(1+u)/(2+2*u+u*u*np.exp(u)),color=green,lw=2.3,label="Repeated levels")
for case,c in [("usual",blue),("fold",green)]:
    subset=[w for w in rows if w["case"]==case and float(w["phase"])==0]
    a.scatter([float(w["r"]) for w in subset],[float(w["down"]) for w in subset],color=c,s=25,zorder=3)
a.annotate("0.0303",xy=(.5,.03),xytext=(.24,.15),color=green,arrowprops=dict(color=green,arrowstyle="-"))
a.set(xlim=(-.03,1.55),ylim=(-.025,.75),xlabel="Steady force magnitude",ylabel="Total excitation strength")
a.legend(loc="upper left",frameon=False,fontsize=10)
b.set_title("Where the strength appears at force 0.5",loc="left",fontsize=12,pad=14)
rows=[s for s in read("dark-lines") if s["case"]=="fold" and float(s["r"])==.5 and float(s["freq"])<4.5]
x=[float(s["freq"]) for s in rows]
y=[1000*float(s["down"]) for s in rows]
b.vlines(x,0,y,color=green,lw=3.5)
b.scatter(x,y,color=green,s=35)
b.axvline(1,color=orange,ls="--",lw=1.7)
b.annotate("Free frequency",xy=(1,7.4),xytext=(1.37,9.2),color=orange,arrowprops=dict(color=orange,arrowstyle="-"))
b.set(xlim=(0,4.35),ylim=(0,10.35),xlabel="Probe frequency / free frequency",ylabel="Line strength  (thousandths)")
for ax in (a,b): ax.grid(axis="y",alpha=.15)
fig.savefig(ROOT/"dark.png",dpi=180)
