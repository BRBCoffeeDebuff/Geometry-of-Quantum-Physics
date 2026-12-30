"""47C. The observer's time and the free pulse optimum."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,green,gray
from onesky import c2
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.6))
r=read("onesky-views")
for mu,col,label in [(-.6,green,"Behind"),(0.,gray,"Side"),(.6,blue,"Ahead")]:
    rows=[j for j in r if float(j["mu"])==mu]
    a.plot([float(x["u"]) for x in rows],[float(x["field"]) for x in rows],
           c=col,lw=2.1,label=label,ls="--" if not mu else "-")
a.axhline(0,c=gray,lw=.6)
a.set(xlim=(0,1),ylim=(-5,11),xlabel="Arrival time / duration",ylabel="Signed field with angular factor removed")
a.set_title("One return looks different around the sky",loc="left",weight="bold",fontsize=11.6)
a.legend(loc="upper center",frameon=False,ncol=3,fontsize=9)
r=read("onesky-data")
b.axhline(c2,c=gray,ls=":")
b.text(.14,c2+.001,"Free waveform ceiling",color=gray,fontsize=9.7)
for name,col,title in [("mode",blue,"Best free shape as acceleration"),
                       ("quadratic",orange,"Quadratic acceleration")]:
    rows=[j for j in r if j["shape"]==name]
    b.plot([float(x["speed"]) for x in rows],[float(x["ratio"]) for x in rows],
           c=col,lw=2.2,marker='o',label=title)
b.set(xlim=(0,.74),ylim=(.095,.150),xlabel="Peak speed / speed of light",
      ylabel="Action / (radiated energy × duration)")
b.set_title("Retardation changes the action per joule",loc="left",weight="bold",fontsize=11.6)
b.legend(loc="lower left",fontsize=9,frameon=False)
fig.tight_layout(pad=1.2,w_pad=2.)
fig.savefig(ROOT/"onesky.png",dpi=180)
