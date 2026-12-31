import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read, ROOT, style, blue, orange, green, gray
style(plt)
D=read("delaycusp-data")
def seq(category,name,key):
    return np.array([float(r[key]) for r in D if r['category']==category and r['model']==name and float(r['scale'])==1])


fig,(a,b,c)=plt.subplots(1,3,figsize=(14,4.35),layout='constrained')
a.plot(np.log2(seq('angle','pair','n')),seq('angle','pair','cost'),color=blue,lw=2.5,label="Harmonic surface")
a.plot(np.log2(seq('angle','pair','n')),seq('angle','pair','kinetic'),color=gray,lw=2.5,label="Squared derivative")
a.set(title="One response curve",xlabel="Grid doublings from one point",ylabel="Normalized cost",ylim=(0,1.7))
a.legend(frameon=False,fontsize=9)
for name,color,label in [('finite',blue,'Finite energy'),('infinite',gray,'Infinite energy'),('required',orange,'Required at variance 0.10')]:
    x=seq('delay',name,'angle')
    b.plot(x,seq('delay',name,'signal')/x,c=color,lw=2.4,label=label)
    c.plot(seq('window',name,'n'),seq('window',name,'cost'),c=color,lw=2.4)
b.set(xscale='log',yscale='log',title='Rate per unit of delay',xlabel='Delay in pulse time units',ylabel='Squared distance or rate / delay')
b.legend(frameon=False,fontsize=8.6,loc='lower right')
c.set(title="Accumulated cost",xlabel='Halvings of smallest delay',ylabel='Cost in the measured range',yscale='log')
c.text(14,3.1,"Infinite energy",color=gray,fontsize=9)
c.text(12,.076,"Finite energy",color=blue,fontsize=9)
c.text(8,.33,"Required for doubles",color=orange,fontsize=9)
fig.savefig(ROOT/'delaycusp.png',dpi=180)
