"""41C. Calibration versus cost, and the necessity of the common-clock premise."""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from common import ROOT,style,read,blue,green,gray,ink,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.4))
for m,color in [(2,blue),(3,green),(8,orange)]:
    rows=[r for r in read('almost-curve') if int(r['m'])==m]
    a.semilogx([float(t['delta']) for t in rows],[float(t['upper']) for t in rows],
               color=color,label=f"{m} channels",lw=2.3)
a.axhline(.7,ls='--',color=gray)
a.scatter([1.e-6],[.69278338],color=green,zorder=5)
a.annotate("69.28%",xy=(1.e-6,.69278338),xytext=(1.1e-8,.774),
           arrowprops={"arrowstyle":"->","color":ink})
a.set(xlim=(1.e-9,1.e-3),ylim=(.66,1.02),xlabel="Tolerance on both defects",
      title="Upper bound on exactly one counted wave")
a.yaxis.set_major_formatter(PercentFormatter(1,0))
a.legend(loc='upper left',frameon=False,fontsize=10)
t=np.linspace(0,.999,300)
s=t/(1+np.sqrt(1-t*t))
b.plot(t,(1-s*s)**2,color=orange,lw=2.3,label="Best shared clock")
b.plot(t,(1-t*t)**2,color=gray,ls='--',lw=2.3,label="First pulse clock")
rows=read('almost-broken')
b.scatter([float(r['b']) for r in rows],[float(r['grid']) for r in rows],color=orange,s=23)
b.set(xlim=(0,1),ylim=(-.03,1.06),xlabel="Separation of the two clocks on the disk",
      ylabel="Squared overlap with a matched pair",title="Allowing a varying determinant")
b.yaxis.set_major_formatter(PercentFormatter(1,0))
b.legend(frameon=False,loc='lower left')
fig.tight_layout(w_pad=2.3)
fig.savefig(ROOT/"almost.png",dpi=180)
