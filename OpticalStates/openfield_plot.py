"""47L. Continuous bands, regular displacements and slow tails."""
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.55))
d=read('openfield-data')
u=read('openfield-tails')
for key,c,l in [('upper',orange,'Construction'),('lower',blue,'Restriction')]:
    a.semilogx([int(r['bins']) for r in d],[float(r[key]) for r in d],'.-',base=2,lw=2,c=c,label=l)
a.axhline(np.pi,c=green,lw=1.4,ls=":",label='Continuum limit')
a.set_xticks([1,4,16,64,256,1024],['1','4','16','64','256','1024'])
a.set(xlabel='Number of measured packets',ylabel='Leading log penalty per √groups',ylim=(2.84,3.94))
a.set_title("Two bounds meet for a continuous band",weight='bold',loc="left",fontsize=11.8)
a.legend(frameon=False,fontsize=9.5,loc='upper right')
for key,c,l in [('energy_tail',orange,'Energy fraction beyond cutoff'),('scaled',blue,'Cutoff × omitted squared amplitude'),
                ('one_large',green,'Chance of an oversized excitation')]:
    b.loglog([int(r['L']) for r in u],[float(r[key]) for r in u],'.-',lw=2,c=c,label=l)
b.set(xlabel="High-frequency cutoff in thermal units",ylabel="Dimensionless quantity",ylim=(.0003,.32))
b.set_title("A finite energy can have a long tail",weight='bold',loc='left',fontsize=11.8)
b.legend(frameon=False,fontsize=9.5,loc='lower left')
fig.tight_layout(pad=1.45)
fig.savefig(ROOT/"openfield.png",dpi=180)
