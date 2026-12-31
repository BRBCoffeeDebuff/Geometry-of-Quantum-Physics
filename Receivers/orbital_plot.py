"""Number-sector yield and time shape on the same circle."""
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.55))
fig.subplots_adjust(left=.07,right=.965,top=.74,bottom=.183,wspace=.29)
fig.text(.07,.90,"One sure quantum gives no preferred time on the circle",size=17,weight="bold")
fig.text(.07,.812,"An extra electron above the filled sea  •  flat target spectrum on the first M harmonics",color=gray)
theta=np.linspace(-np.pi,np.pi,801)
for n,c in [(1,blue),(4,green),(8,orange)]:
    y=abs(np.exp(-1j*np.outer(theta,np.arange(1,n+1))).sum(axis=1))**2/n
    a.plot(theta/(2*np.pi),y,label="M = "+str(n),color=c,lw=2.3)
a.set(xlabel="Time in periods",ylabel="Relative one-quantum intensity",xlim=(-.5,.5),ylim=(0,8.6))
a.set_xticks([-.5,-.25,0,.25,.5])
a.legend(frameon=False)
rows=read("orbital-data")[:20]
for key,c,label in [("overlap",blue,"Target projection"),("exact",orange,"Exact shape on every single")]:
    y=np.array([float(x[key]) for x in rows])
    b.plot(np.arange(1,len(y)+1),y,"o-",label=label,color=c,lw=2,markersize=4.5)
    b.annotate(format(y[7],".1%"),(8,y[7]),xytext=(0,12 if key=="overlap" else -20),
               textcoords="offset points",color=c,ha="center",weight="bold")
b.set(xlabel="Number of harmonics  M",ylabel="Best probability per launch",xlim=(.5,20.5),ylim=(0,1.05))
b.set_xticks([1,4,8,12,16,20])
b.legend(frameon=False)
fig.savefig(ROOT/"orbital.png",dpi=180)
