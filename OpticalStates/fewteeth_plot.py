"""44Z. Timing margin, finite calibration and the unresolved slope."""
from math import pi
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.6))
rows=read("fewteeth-data")
for val,c in ((1.5,blue),(1.8,orange),(1.96,green)):
    sel=[q for q in rows if abs(float(q["B"])-val*pi)<1e-8 and float(q["e"])==1.e-5]
    a.loglog([2*int(q["m"]) for q in sel],[100*float(q["bound"]) for q in sel],
             "o-",color=c,label=f"{val*50:g}% of a period")
a.axhline(3,lw=1,ls="--",color=gray)
a.text(6.3,3.45,"Target",ha="right",color=gray,fontsize=9)
a.set(xlabel="Number of calibrated tones",ylabel="Power error bound (percentage points)",xticks=[4,8,16,32,64,128,256])
a.set_xticklabels([4,8,16,32,64,128,256])
a.legend(frameon=False,fontsize=9,loc="lower left")
a.set_ylim(.15,155)
a.set_title("A tighter deadline needs fewer tones",loc="left",fontsize=12,weight="bold")
w=read("fewteeth-shift")
e=np.array([float(q["e"]) for q in w])
b.loglog(e,[float(q["change"]) for q in w],lw=3,color=blue,label="Halfway error from a small shift")
b.loglog(e,np.sqrt(e),ls="--",color=orange,lw=1.5,label="Square root of calibration error")
b.loglog(e,e,color=gray,lw=1.5,label="Calibration error itself")
b.set(xlabel="Bad power at each calibrated peak",ylabel="Absolute fraction")
b.set_title("A small offset hides near a peak",loc="left",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9,loc="lower right")
for ax in (a,b):
    ax.grid(alpha=.14)
fig.tight_layout(pad=1.2,w_pad=2.)
fig.savefig(ROOT/"fewteeth.png",dpi=180)
