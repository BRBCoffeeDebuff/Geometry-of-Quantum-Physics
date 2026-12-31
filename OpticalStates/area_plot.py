"""Missing mode area versus missed remote records."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.95,5.3))
fig.subplots_adjust(left=.079,right=.968,top=.75,bottom=.194,wspace=.28)
fig.suptitle("A detector can see light that the reference misses",x=.032,y=.964,ha="left",weight="bold",fontsize=17)
x=np.linspace(0,7,501)
for h,eta,c,label in [(0,1,blue,"Aligned"),(.3,1,orange,"30% outside the mode"),(0,.7,green,"30% lost")]:
    a.plot(x,np.exp(-x)*(1-eta+eta*(1-h)*x),lw=2.4,color=c,label=label)
a.set_title("A    One excitation, one displaced port",loc="left",pad=12,weight="bold")
a.set(xlabel="Squared reference amplitude",ylabel="Quiet probability",ylim=(-.01,.442),xlim=(0,7))
a.legend(frameon=False,fontsize=10.2)
r=[w for w in read("area-remote") if w["h"]=="0.3" and w["r"]=="0.5" and w["a_real"]=="0" and w["a_imag"]=="0"]
y=[float(w["A"]) for w in r]
b.plot(x,.35*(1-np.exp(-x)*(1+x)),lw=2.6,c=orange)
b.axhline(.35,c=orange,lw=1.1,ls="--")
b.axhline(y[0],c=blue,lw=2)
b.text(.22,.518,"Observed local quiet fraction  0.50",fontsize=10.5,color=blue)
b.text(.22,.365,"Full integral  0.35",fontsize=10.5,color=orange)
b.text(3.9,.169,"Integral over a\\nfinite scan",fontsize=10.5,color=orange)
b.set_title("B    Split equally, then ignore one port",loc="left",pad=12,weight="bold")
b.set(xlabel="Upper limit on squared reference amplitude",ylabel="Integrated joint quiet probability",xlim=(0,7),ylim=(-.01,.61))
fig.text(.032,.037,"The second detector counts both optical modes. The displacement acts on one. A normal loss of light changes the curve differently.",fontsize=10,color=gray)
fig.savefig(ROOT/"area.png",dpi=180)
