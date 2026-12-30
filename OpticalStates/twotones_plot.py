"""47K. Local calibrations and exactly independent lights."""
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.65))
u=read("twotones-split")
p=read("twotones-data")
x=[float(r['f']) for r in u]
for key,c,l in [('complete',blue,'Whole receiver thermal'),('individual',orange,'Each tone separately thermal')]:
    a.plot(x,[float(r[key]) for r in u],lw=2.5,c=c,label=l)
a.set(xlabel="Fraction of difference energy at lower frequency",ylabel="Leading penalty per square root of group count",
      ylim=(1.98,3.65),xlim=(0,1))
a.set_title("A joint calibration changes the law",loc="left",weight="bold",fontsize=12)
a.legend(loc='upper center',frameon=False,fontsize=9.6)
for typ,c,l in [('joint',blue,'Whole receiver'),('separate',orange,'Individual tones')]:
    d=[r for r in p if r['mode']==typ and float(r['f'])==.5]
    x=[int(r['L']) for r in d]
    b.plot(x,[float(r["scaled"]) for r in d],'.-',lw=2.4,c=c,label=l)
    b.plot(x,[float(r["scaled_packet"]) for r in d],'--',c=c,lw=1.5)
    b.axhline(float(d[0]['target']),ls=':',c=c,lw=1.7)
b.plot([],[],c=gray,ls='--',label='Constructed wave')
b.plot([],[],c=gray,ls=':',label='Limiting cost')
b.set_xscale("log",base=2)
b.set_xticks(x,[str(k) for k in x])
b.set_title("Equal split at two different frequencies",loc="left",weight="bold",fontsize=12)
b.set(xlabel="Cutoff in thermal energy units",ylabel="Cutoff times loss of real overlap",ylim=(0,3.65))
b.legend(loc="upper center",ncol=2,frameon=False,fontsize=9)
fig.tight_layout(pad=1.45)
fig.savefig(ROOT/"twotones.png",dpi=180)
