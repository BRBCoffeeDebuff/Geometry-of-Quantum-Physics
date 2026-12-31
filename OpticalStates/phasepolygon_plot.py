"""50H. Polar support line gaps near 15 degrees."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
data=read("phasepolygon-vertices")
fig,a=plt.subplots(figsize=(8.8,4.2),layout="constrained")
t=np.linspace(-.34,.34,601)
a.axhline(1/np.cos(np.pi/12),ls=":",c=gray,lw=1.4,label="Alignment that hides both tests")
a.plot(np.sin(t),np.cos(t),ls="--",c=gray,label="Full disk")
for tag,label,color in [("references","12 reference points",orange),("marked","24 tested points",blue),("regular","24 equal steps",green)]:
    z=np.array([complex(float(r["x"]),float(r["y"])) for r in data if r["polygon"]==tag])*np.exp(-1j*np.pi/12)
    z=np.r_[z,z[0]]
    a.plot(z.imag,z.real,marker="o",ms=4,lw=1.8,c=color,label=label)
a.set(xlim=(-.32,.32),ylim=(.939,1.045),xlabel="Hidden coefficient across the bisector",ylabel="Along the bisector")
a.set_title("Extra preparation points exclude a hidden alignment",fontsize=12,weight="bold")
a.legend(loc="lower center",ncol=2,fontsize=8.5,frameon=False)
fig.savefig(ROOT/"phasepolygon.png",dpi=180)
