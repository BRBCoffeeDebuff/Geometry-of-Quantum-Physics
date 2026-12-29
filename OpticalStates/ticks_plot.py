"""38J. Phase and memory matter to clocked measurements."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.7),layout="constrained")
data=read('ticks-wave')
x,y,z=[np.array([float(r[k]) for r in data]) for k in ['t','causal','zero']]
a.axvspan(0,1.1,color='#f9eae4')
a.plot(x,z,c=orange,lw=2,ls='--')
a.plot(x,y,c=blue,lw=2)
a.text(.08,1.43,'Future',c=orange)
a.text(-1.89,1.17,'Past only',c=blue)
a.annotate('',xy=(-.45,.82),xytext=(-1.4,1.12),
           arrowprops=dict(arrowstyle='->',color=blue))
a.text(.16,.72,'Zero phase',c=orange)
a.set(xlim=(-2.05,1),ylim=(-.1,1.58),xlabel='Time relative to the tick',
      ylabel='Weight applied to the signed field')
a.set_title('Equal spectra can use different times',loc='left',pad=14)
r=[v for v in read('ticks-cut') if v['cut']=='smooth' and v['band']=='512']
L,A,B=[np.array([float(v[k]) for v in r]) for k in ['L','real','skew']]
b.loglog(L,np.hypot(A,B),color=green,lw=2,marker='o')
b.text(.63,.0016,'At one period or less,\nwindows are disjoint',color=green,fontsize=10)
b.set_xticks(L,[str(v).removesuffix('.0') for v in L])
b.minorticks_off()
b.set(xlabel="Retained past in clock periods",ylabel="Magnitude of one-tick mode overlap",
      ylim=(1e-7,.24))
b.set_title("Cutting the memory changes the result",loc='left',pad=14)
fig.savefig(ROOT/'ticks.png',dpi=180)
