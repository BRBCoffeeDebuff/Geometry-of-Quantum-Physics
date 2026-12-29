"""Equal local speeds leave a detectable difference in mean energy."""
from common import read,ROOT,blue,orange,gray,green,style
import numpy as np
import matplotlib.pyplot as plt
style(plt)
r=read("height-data")
col=lambda k:np.array([float(v[k]) for v in r])
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,5.4))
fig.subplots_adjust(left=.074,right=.967,top=.69,bottom=.18,wspace=.29)
fig.text(.04,.907,"The same local response can conceal less energy",fontsize=16.2,weight="bold")
fig.text(.04,.814,"Both pulses change equally fast under time shifts and smoothing. The energy ceiling predicts a vacuum match.",color=gray)
x=np.arange(4)
for pane,keys,top,ylabel,title in [(a,("E","bent"),1.19,"Mean energy in calibrated units","Only the linear source reaches the ceiling"),
                                  (b,("p0","p1"),1.10,"Probability of matching silence","The bent response is closer to silence")]:
    for j,k in enumerate(keys):
        c=(blue,orange)[j]
        pane.bar(x+(j-.5)*.34,col(k),width=.34,color=c,label=("Linear","Circular component")[j])
    pane.set(xticks=x,xticklabels=["0","0.25","1","3"],ylim=(0,top),xlabel="Smoothing depth in time units",ylabel=ylabel)
    pane.set_title(title,pad=13,size=12)
a.legend(loc="upper right",frameon=False,fontsize=10)
for k,d in [("E",-.17),("bent",.17)]:
    val=col(k)[0]
    a.text(d,val+.028,f"{val:.3f}",ha="center",size=9)
for k,d in [("p0",-.17),("p1",.17)]:
    val=col(k)[0]
    b.text(d,val+.028,f"{val:.3f}",ha="center",size=9)
fig.savefig(ROOT/"height.png",dpi=180)
