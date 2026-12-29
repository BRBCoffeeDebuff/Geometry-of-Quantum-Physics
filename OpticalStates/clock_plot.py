"""A clock distortion that preserves action but costs energy."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.85,4.9))
fig.subplots_adjust(left=.078,right=.97,top=.755,bottom=.18,wspace=.29)
fig.suptitle("The same action can take more energy",x=.034,y=.962,ha="left",weight="bold",fontsize=17)
t = np.linspace(-np.pi,np.pi,1201)
g = np.exp(1j*t)
y = (g-.6)/(1-.6*g)
a.plot(t/(2*np.pi),np.sin(t),c=gray,lw=2,label="Original")
a.plot(t/(2*np.pi),y.imag,c=blue,lw=2.5,label="Retimed")
a.set(xlim=(-.5,.5),ylim=(-1.18,1.48),ylabel="Accumulated waveform",xlabel="Time (periods)")
a.legend(ncol=2,frameon=False,fontsize=10,loc='upper center')
a.set_title("A    Speed up part of a cycle",loc="left",weight="bold",pad=13)
rows = read('clock-data')
r = [rows[0],rows[1],rows[4]]
for j,(key,c,txt) in enumerate([("cos_action",blue,"Cosine action"),("sin_action",green,"Sine action"),("cos_energy",orange,"Cosine energy")]):
    b.bar(np.arange(3)+(j-1)*.25,[float(v[key]) for v in r],width=.22,color=c,label=txt)
b.set(ylabel="Ratio to original value",ylim=(0,2.72))
b.set_xticks(range(3),["Time shift","Disk map","Clock ripple"])
b.legend(frameon=False,ncol=3,loc="upper center",fontsize=8.7,handlelength=1.1,columnspacing=1.05)
b.axhline(1,ls=':',lw=1,c=gray)
b.set_title("B    Compare two clock changes to a shift",loc="left",weight="bold",pad=13)
fig.savefig(ROOT/"clock.png",dpi=180)
