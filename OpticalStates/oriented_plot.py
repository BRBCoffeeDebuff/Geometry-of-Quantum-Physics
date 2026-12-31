"""Signed area and the quiet readout for local phase reversal."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,green,gray,blue,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.85))
fig.subplots_adjust(left=.08,right=.97,top=.757,bottom=.21,wspace=.33)
fig.text(.05,.92,"Preserving area still leaves the question of orientation",weight="bold",size=17)
fig.text(.05,.849,"A magnifier can make an inferred probability negative. Reversing one arm can take it above one.",size=11)
for ax in (a,b):
    ax.set_ylabel("Predicted probability of silence")
    ax.set_xticks([1,1.3,2,3],["1","1.3","2","3"])
a.axhspan(-1.36,0,color="#f9e8df")
a.axhline(0,color=gray,lw=.8)
a.set_ylim(-1.36,1.17)
for w,c,title in [(0,green,"Empty"),(.25,orange,"One excitation in 25% of trials")]:
    d=[x for x in read("oriented-scale") if float(x["one_weight"])==w]
    a.plot([float(x["magnification"]) for x in d],[float(x["quiet"]) for x in d],
           "o-",label=title,color=c)
a.legend(frameon=False,fontsize=10,loc="lower left")
a.set_xlabel("Magnification of both components")
b.set_ylim(.56,1.255)
b.axhspan(1,1.255,color="#f9e8df")
b.axhline(1,color=gray,lw=.8)
for tag,c,title in [("perfect",orange,"Perfect reversal"),("noisy",green,"Noisy reversal"),("bypass",blue,"Bypass")]:
    d=[x for x in read("oriented-data") if x["mode"]==tag and float(x["transmission"])==.5]
    b.plot([float(x["gain"]) for x in d],[float(x["quiet"]) for x in d],"o-",label=title,color=c)
b.legend(frameon=False,loc="lower left",fontsize=10)
b.set_xlabel("Initial stretch before the splitter")
fig.text(.05,.044,"Shaded regions are forbidden. Left   •   A hypothetical reversible magnifier.     Right   •   Half transmission and one blank reference.",size=10,color=gray)
fig.savefig(ROOT/"oriented.png",dpi=180)
