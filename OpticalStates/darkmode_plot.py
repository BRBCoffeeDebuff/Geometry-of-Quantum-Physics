"""48S. A pulse that transmits well leaves a badly observed partner."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.4),layout="constrained")
r=read("darkmode-bounds")
m=[int(t['M']) for t in r]
for key,label,color in [('strong','Smooth half sine',blue),('weak','Alternating signs',orange)]:
    a.plot(m,[100*float(t[key]) for t in r],lw=2.5,marker='o',color=color,label=label)
a.set(xlabel="Number of input times",ylabel="Power at one exit (%)",xticks=m,ylim=(0,100))
a.legend(frameon=False,loc='center right')
a.set_title("Two directions at the same exit",weight='bold',pad=12)
b.semilogy(m,[float(t['TV_gain']) for t in r],lw=2.5,marker='o',color=green)
b.set(xlabel="Number of input times",ylabel="Largest local error amplification",xticks=m)
b.set_title("Inferring the single probability",weight="bold",pad=12)
b.text(.05,.94,"Up to four photons, 90% efficiency",transform=b.transAxes,va='top')
fig.savefig(ROOT/"darkmode.png",dpi=180)
