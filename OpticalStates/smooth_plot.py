"""39D. Same control and different dynamics, then change the control."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,ink,gray,green,blue,orange
style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.3,5.3))
fig.subplots_adjust(left=.068,right=.974,top=.72,bottom=.223,wspace=.27)
fig.text(.03,.912,"Can the receiver pass through the middle?",weight="bold",fontsize=19)
fig.text(.03,.836,"At rest with one unit of wave action. The same classical equations respond very differently when we change the control.",color=gray)
data=read('smooth-sample')
for i,col in [(32,gray),(64,blue),(128,green)]:
    v=[r for r in data if float(r['q'])==0. and float(r['g'])==1/i]
    x=np.array([float(r['angle']) for r in v])/(2*np.pi)
    y=np.array([float(r['final']) for r in v])
    ax.plot(np.r_[x,1.],np.r_[y,y[0]],color=col,marker='.',ms=2.3,lw=1.4,label='1/'+str(i))
ax.axhline(.5,color=orange,ls='--',lw=1.6)
ax.text(.29,.551,"Half-step threshold",fontsize=10,color=orange)
ax.set(xlim=(0,1),ylim=(-.25,1.04),xlabel="Starting phase (turns)",ylabel="Final momentum change")
ax.set_title("The original frequency sweep",weight='bold',fontsize=12,pad=11,color=ink)
ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.0),ncol=3,fontsize=9)
r=read('smooth-follow')
for key,col,name in [('exact_start',green,'Matched phase'),('wrong',blue,'Error of −0.1 rad'),('opposite',orange,'Opposite phase')]:
    bx.plot([float(v['t']) for v in r],[float(v[key]) for v in r],lw=2,color=col,label=name)
bx.set(xlim=(0,128),xlabel="Time in model units",ylabel="Momentum change")
bx.set_title("A sweep following classical motion",weight='bold',fontsize=12,pad=11,color=ink)
bx.legend(frameon=False,fontsize=9,loc='best')
fig.text(.03,.05,"Calculated classical trajectories. On the left, at strength 1/128 the full quantum calculation predicts a step on 49.10% of launches.",fontsize=10,color=gray)
fig.savefig(ROOT/'smooth.png',dpi=180)
