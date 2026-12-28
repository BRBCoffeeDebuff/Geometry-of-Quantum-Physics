"""Independent hidden controls can preserve a limit that a common control destroys."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,gray,orange,green,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,6.35))
fig.subplots_adjust(left=.079,right=.968,top=.73,bottom=.245,wspace=.29)
fig.text(.034,.92,"How much can the two optical arms differ?",size=16,weight="bold")
fig.text(.034,.844,"Two random receivers out of four. Each sees one field after an independent, private change of phase and power.",color=gray)
v=[r for r in read("blur-curve") if r["m"]=="4"]
d,p,q=[100*np.array([float(r[k]) for r in v]) for k in ("d","sharp","coupled")]
a.plot(d,q,ls="--",color=gray,lw=1.9,label="Coupling bound")
a.plot(d,p,color=blue,lw=2.6,label="Exact ceiling")
a.scatter([20],[200/3],s=49,zorder=5,color=blue)
a.annotate("Test setting",xy=(20,66.8),xytext=(3,82),arrowprops=dict(arrowstyle="->",color=blue),color=blue,fontsize=10)
a.set_title("Classical fields with arbitrary local responses",loc="left",weight="bold",size=11.7,pad=14)
a.set(xlim=(0,100),ylim=(60,102),xlabel="Total variation between local input laws (%)",
      ylabel="Most launches with exactly one report (%)")
a.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,-.31),ncol=2,fontsize=9.5)
t=read("blur-loss")
x,p,q=[np.array([float(r[k]) for r in t]) for k in ("width","ceiling","single")]
b.plot(x,p*100,color=blue,lw=2.6,label="Classical ceiling")
b.plot(x,q*100,color=green,lw=2.6,label="Photon mixture")
b.fill_between(x,p*100,q*100,where=p<q,color="#d8ede7",interpolate=True)
b.axhline(70,ls=":",lw=1.8,color=gray)
b.plot([.12,.12],[200/3,73.77751],color=orange,marker="o",lw=2.3,markersize=5)
b.annotate("Test setting",xy=(.12,74.5),xytext=(.153,85),color=orange,
           arrowprops=dict(arrowstyle="->",color=orange),fontsize=10)
b.text(.375,71.4,"Decision at 70%",color=gray,fontsize=9.5)
b.set_title("Extra loss reduces the predicted signal",loc="left",weight="bold",size=11.7,pad=14)
b.set(xlim=(0,.6),ylim=(55,102),xlabel="Width of random log power loss",ylabel="Launches with exactly one report (%)")
b.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,-.31),ncol=2,fontsize=9.5)
fig.text(.034,.042,"A hidden log power difference up to 0.024 is allowed. Shared randomization, a visible switch or a second wave mode can invalidate the ceiling.",size=10,color=gray)
fig.savefig(ROOT/"blur.png",dpi=180)
