"""41T. The same intensity spectrum can hide a different cost."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,green,orange,blue,ink

style(plt)
d=read("twinpower-curves")
f=lambda k:np.array([float(x[k]) for x in d])
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,4.6))
fig.subplots_adjust(left=.082,right=.97,bottom=.18,top=.76,wspace=.32)
fig.text(.02,.91,"Same energy spectrum, different wave histories",fontsize=18,weight="bold")
a.set_title("Spectrometer",loc="left",pad=12,fontsize=13)
b.set_title("Clock with a fixed origin",loc="left",pad=12,fontsize=13)
for name,color,ls in [("A",green,"-"),("B",orange,"--")]:
    a.plot(f("x"),f("spec"+name),c=color,ls=ls,lw=3.1 if name=="A" else 2.1,label="Pulse "+name)
    b.plot(f("t"),f("trace"+name),c=color,ls=ls,lw=2.5,label="Pulse "+name)
a.set(xlabel="Angular frequency × twice the width",ylabel="Probability density",xlim=(0,14),ylim=(0,None))
a.legend(frameon=False,loc="upper right")
b.set(xlabel="Time / twice the width",ylabel="Probability density",xlim=(-2,2),ylim=(0,None))
b.legend(frameon=False,loc="upper left")
fig.savefig(ROOT/"twinpower.png",dpi=180)
