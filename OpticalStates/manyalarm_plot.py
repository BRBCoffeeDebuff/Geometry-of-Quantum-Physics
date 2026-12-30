"""48M. A single common phase becomes expensive for many photons."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,orange,green,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.1),layout='constrained')
s=[r for r in read("manyalarm-data") if r["k"]=="3" and float(r["offset"])==0]
for key,c,label in [('few',orange,'Three choices'),('full',green,'Four choices')]:
    a.loglog([int(r['width']) for r in s],[float(r[key]) for r in s],color=c,label=label,lw=2,marker='o')
a.axhline(1/32,color=ink,ls=':',label="Guaranteed floor with four")
a.set(xlabel='Time slots per packet',ylabel='Probability of collecting all three')
a.set_title("How three photons evade three tests",weight='bold',pad=10)
a.legend(loc='lower left',frameon=False,fontsize=9)
s=read('manyalarm-cost')
for key,c,label in [('ideal',blue,'Ideal'),('lossy',green,'90% efficiency')]:
    b.semilogy([int(r['k']) for r in s],[float(r[key]) for r in s],color=c,lw=2,label=label,marker='o')
b.axhline(.002,ls='--',color=orange,label='Twice the error allowance')
b.set(xlabel="Number of photons to expose",ylabel="Best guaranteed alarm probability")
b.set_title("Each extra photon costs a factor of four",weight='bold',pad=10)
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"manyalarm.png",dpi=180)
