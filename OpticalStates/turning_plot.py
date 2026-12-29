"""Contact terms vanish between separated pulses while a phase tail remains."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,style,blue,orange,gray
from turning import continued
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.3))
fig.subplots_adjust(left=.079,right=.965,top=.72,bottom=.208,wspace=.27)
fig.text(.045,.919,"What two separated pulses cannot tell us",size=17,weight="bold")
fig.text(.045,.836,"Adding a local energy cost leaves the separated real response unchanged. Its positive-frequency phase reaches across the gap.",size=10.7)
d=np.linspace(0,4.2,841)
h,g=np.array([continued(x,0.) for x in d]).T
for ax,v,w,title in [(a,h.real,g.real,'Real cross term'),(b,h.imag,g.imag,'Imaginary cross term')]:
    ax.axvspan(2,4.2,color='#e6f2f3')
    ax.axhline(0,color=gray,lw=.8)
    ax.plot(d,v,color=blue,lw=2.7,label="Minimum sheet")
    ax.plot(d,v+w,color=orange,lw=2.15,ls='--',label="With added energy term")
    ax.set_xlim(0,4.2)
    ax.set_xticks([0,1,2,3,4])
    ax.set_xlabel("Center separation in half-widths")
    ax.set_title(title,loc="left",size=12)
    ax.text(.735,.89,'No overlap',transform=ax.transAxes,ha='center',fontsize=10,color=gray)
a.set_ylim(-1.55,3.2)
a.set_ylabel("Action in chosen units")
a.legend(loc='upper left',bbox_to_anchor=(.25,.84),frameon=False,fontsize=9)
b.set_ylim(-2.25,.67)
b.plot([3],[continued(3,0.)[1].imag],'o',color=orange,ms=5)
b.annotate('Extra term at 3\n+0.03066',xy=(3,.03),xytext=(2.45,-.89),fontsize=10,arrowprops={'arrowstyle':'->','color':gray},color=gray)
fig.text(.045,.047,"The blue imaginary term vanishes once the supports separate. Reversing the frequency orientation reverses both imaginary curves.",size=10,color=gray)
fig.savefig(ROOT/"turning.png",dpi=180)
