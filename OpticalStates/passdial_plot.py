"""44T. Separate amplitude and intensity and show a near-extremal resonance."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,green,orange,gray,ROOT
from passdial import reference

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.45))
r=read("passdial-data")
x=[float(q["deg"]) for q in r]
for key,c,name in [("ideal",blue,"One pass"),("causal",orange,"Five passive delays")]:
    a.plot(x,[float(q[key]) for q in r],lw=2.35,color=c,label=name)
a.set(xlim=(0,180),xticks=np.arange(0,181,30),xlabel="Phase (degrees)",ylabel="First output probability")
a.legend(frameon=False,fontsize=9)
a.set_title("The same curvature at a match",loc="left",weight="bold",fontsize=12)
ang=np.linspace(29.5,30.5,4097)
z=np.exp(1j*np.radians(ang))
b.plot(ang,(1+z.real)/2,color=blue,label="One pass",lw=2.2)
for eta,col in [(.05,green),(.01,orange)]:
    c=(6-eta)/(6+eta)
    b.plot(ang,(1+reference(z,c,6).real)/2,color=col,label=f"Slope limit {1+eta:.2f}",lw=2.1)
b.set(ylim=(-.05,1.05),xlim=(29.5,30.5),xticks=[29.5,29.75,30,30.25,30.5],xlabel="Phase near the resonance (degrees)",ylabel="Reference-arm yes probability")
b.legend(frameon=False,fontsize=9,loc="lower right")
b.set_title("A narrow error survives a tight limit",loc="left",weight="bold",fontsize=12)
for ax in (a,b):
    ax.grid(alpha=.14)
fig.tight_layout(pad=1.5,w_pad=2.2)
fig.savefig(ROOT/"passdial.png",dpi=180)
