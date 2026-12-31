"""48Y. A timing witness and its visibility boundary."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.5),layout="constrained")
r=read("phasecards-test")
for key,c,t in [('coherent',blue,'Coherent pair'),('independent',orange,'Largest aligned harmonic'),
                ('mixed',green,'Incoherent pair')]:
    a.plot([np.degrees(float(q['phi'])) for q in r],[100*float(q[key]) for q in r],lw=2.4,label=t,color=c)
a.set(xlabel="Scanned phase (degrees)",xticks=np.arange(0,181,30),ylabel="Same minus split per 100 launches",ylim=(-27,19))
a.set_title("Both photons at the middle time",weight='bold',pad=12)
a.legend(frameon=False,fontsize=9,loc='lower center',ncols=2,columnspacing=.9)
x=np.arange(1,18)
b.plot(x,2**(1/x-1),color=blue,lw=2.4,marker='o',label='Pulse witness threshold')
b.axhspan(0,.5,color=green,alpha=.14,label='All states admit angle lists')
b.set(xlabel='Photons in the pulse',ylabel='Path overlap',xticks=[1,2,4,6,8,10,12,14,16],ylim=(.36,1.05))
b.set_title("Where independent routing can fail",weight='bold',pad=12)
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"phasecards.png",dpi=180)
