"""39A. What changes when the pulse knows the starting offset."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,ink,blue,green,orange,gray
style(plt)
data={r['pulse']:r for r in read('band-data')}
scan=read('band-scan')
fig,(ax,bx)=plt.subplots(1,2,figsize=(12,5.15))
fig.subplots_adjust(top=.717,bottom=.215,left=.07,right=.967,wspace=.29)
fig.text(.028,.905,"How wide a range can one pulse cover?",fontsize=19,weight="bold")
fig.text(.03,.834,"Each pulse has the same strength and duration. Only the last control is told the starting momentum on each launch.",color=gray)
for key,col,name in [('flat',blue,'Fixed'),('scan',green,'Scanned')]:
    r=[v for v in scan if v['pulse']==key]
    ax.plot([float(v['q']) for v in r],[float(v['hit']) for v in r],color=col,lw=2.4,label=name)
ax.set(xlim=(-.25,.25),ylim=(-.018,1.03),xticks=[-.25,-.125,0,.125,.25],
       xlabel="Initial momentum offset",ylabel="Probability of one step")
ax.set_title("Which offsets respond?",weight="bold",fontsize=12,color=ink,pad=11)
ax.legend(frameon=False,fontsize=9,loc="upper right")
keys=['flat','flip','scan','informed']
y=[float(data[k]['mean_hit']) for k in keys]
xs=np.arange(len(keys))
bx.bar(xs,y,width=.62,color=[blue,gray,green,orange],zorder=1)
b=float(data['flat']['limit'])
bx.plot([-.45,2.42],[b,b],ls='--',lw=1.6,color=ink)
bx.text(-.4,b+.035,"26.54% ceiling for a common pulse",fontsize=9.5)
for i,a in enumerate(y):
    bx.text(i,a-.041,f"{a:.2%}",ha='center',va='center',fontsize=9.5,color="white",weight="bold")
bx.set(xlim=(-.58,3.56),ylim=(-.003,1.03),xticks=xs,xticklabels=['Fixed','Sign flip','Scan','Informed'],
       xlabel="Control used",ylabel="Mean probability")
bx.tick_params(axis='x',labelsize=10)
bx.set_title("Uniformly distributed offsets",weight="bold",fontsize=12,color=ink,pad=11)
fig.text(.03,.045,"Calculated for one incident photon. The ceiling applies to the average over the band, so individual peaks can exceed it.",color=gray,fontsize=10.4)
fig.savefig(ROOT/'band.png',dpi=180)
