"""46U. Optical equality conceals local transfers even with equally spaced labels."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,gray,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.6))
rows=read('anchorpaths-levels')
y=[r for r in rows if r['d']=='32' and r['label']=='1']
xx=np.arange(3)
for j,col in enumerate([blue,green]):
    q=y[j]
    e=np.zeros(3)
    k=int(q['first'])
    e[k:k+2]=float(q['energy']),float(q['other_energy'])
    a.bar(xx+.25*j,e,width=.23,color=col,label=f"Hidden level {j+1} (50%)")
a.bar(xx-.25,[0,1,0],width=.23,color=orange,label='Intended')
a.axhline(.6,c=gray,ls=':',lw=1.2)
a.text(-.38,.615,"Threshold",color=gray,fontsize=9)
a.set_xticks(xx,labels=['Receiver 1','Receiver 2','Receiver 3'])
a.set(xlabel="Input on the second path of 32",ylabel="Stored energy in target units",ylim=(0,1.33))
a.set_title("Perfect optical return, misplaced energy",loc="left",weight="bold",fontsize=11.6)
a.legend(loc='upper center',frameon=False,ncol=2,fontsize=9)
z=[r for r in read("anchorpaths-data") if r['uniform'] and int(r['d'])>=12]
for field,c,label in [('weighted',blue,'40% on each end'),('uniform',orange,'Equal weights')]:
    b.plot([int(r['d']) for r in z],[100*(float(r[field])-1) for r in z],
           c=c,label=label,lw=2.4,marker='o',ms=4.5)
b.axhline(0,c=gray,ls=":",lw=1.4)
b.set(xlabel="Number of paths",ylabel="Mean energy above target (%)",ylim=(-.5,5.5))
b.set_title("A change of calibration exposes the cost",loc="left",weight="bold",fontsize=11.6)
b.legend(loc="upper right",frameon=False,fontsize=9.5)
b.set_xticks([12,16,24,32,48,64])
fig.tight_layout(pad=1.4,w_pad=2.2)
fig.savefig(ROOT/"anchorpaths.png",dpi=180)
