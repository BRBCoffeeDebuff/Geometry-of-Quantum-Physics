"""48D. Equal total leakage, different accessible histories."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.4),layout='constrained')
data=read("sumloop-scan")
for name,c,label,ls in [('limit',ink,'Best possible','--'),('fifty',green,'50 per mode','-'),
                        ('one',blue,'1 per mode','-'),('vacuum',orange,'Vacuum','-')]:
    a.plot([float(r['fraction']) for r in data],[float(r[name]) for r in data],
           color=c,label=label,ls=ls,lw=2)
a.set(xlabel='Fraction of total leakage between the two kicks',ylabel='Recovered fringe contrast',
      ylim=(0,1.06),xlim=(0,1))
a.set_title("Where the oscillator leaks matters",weight="bold",pad=12)
a.legend(frameon=False,fontsize=9)
data=[r for r in read("sumloop-data") if r['taps']=="two" and r['i']=='0']
for j,k,col,label in [('1','recovered',blue,'First vs middle'),('2','recovered',green,'First vs last'),
                      ('1','raw',orange,'First vs middle, no correction')]:
    s=[r for r in data if r['j']==j and int(r['n'])]
    b.semilogx([int(r['n']) for r in s],[float(r[k]) for r in s],color=col,marker='o',label=label)
b.axhline(.60653066,ls=':',color=blue,lw=1.3)
b.set(xlabel="Initial excitation per mode",ylabel='Fringe contrast',ylim=(-.03,1.05))
b.set_title("A longer interval can be easier to erase",weight="bold",pad=12)
b.legend(loc='lower right',frameon=False,fontsize=9)
fig.savefig(ROOT/"sumloop.png",dpi=180)
