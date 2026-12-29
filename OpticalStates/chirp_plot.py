"""39B. Show the edge of the band separately from its average."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,green,orange,gray,ROOT,ink

style(plt)
data=read('chirp-data')
scan=read('chirp-scan')
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.3,5.3))
fig.subplots_adjust(top=.725,bottom=.225,wspace=.25,left=.065,right=.976)
fig.text(.033,.912,"A sweep that ends too soon",weight="bold",fontsize=19)
fig.text(.034,.839,"Every run uses the same integrated squared strength. Reaching the best average can still leave both edges behind.",color=gray)
for label,col,name in [('matched',blue,'Ends at the band'),('wider',green,'Goes past both ends')]:
    r=[v for v in scan if v['pulse']==label and float(v['g'])==1/128]
    ax.plot([float(v['q']) for v in r],[float(v['hit']) for v in r],
            color=col,lw=1.4,label=name)
ax.set(xlabel="Starting momentum offset",ylabel="Chance of one step",xlim=(-.255,.255),
       xticks=[-.25,-.125,0,.125,.25],ylim=(0,.72))
ax.set_title("A long pulse at strength 1/128",weight="bold",color=ink,fontsize=12,pad=10)
ax.legend(frameon=False,fontsize=9,loc='lower center',ncol=2,handlelength=1.4,columnspacing=1.1)
for label,key,col,sym,name in [('matched','mean',blue,'o','Mean, matched'),
        ('matched','left',orange,'s','Left edge, matched'),('wider','left',green,'D','Left edge, wider')]:
    r=[v for v in data if v['pulse']==label]
    bx.plot(np.arange(5),[float(v[key]) for v in r],lw=2,ms=5,marker=sym,color=col,label=name)
bx.axhline(.5,lw=1,color=gray,ls='--')
bx.axhline(.5*(1-2**(-.5)),lw=1,color=gray,ls='--')
bx.set(xticks=np.arange(5),xticklabels=['8','16','32','64','128'],xlabel="Inverse strength, longer pulses to the right",
       ylim=(0,.72),ylabel="Chance of one step")
bx.set_title("The average and an edge",weight="bold",color=ink,fontsize=12,pad=10)
bx.legend(frameon=False,fontsize=9,ncol=2,loc="upper left",columnspacing=.75,handlelength=1.4)
fig.text(.034,.055,"Dashed lines show the limiting average of 50% and the 14.64% edge value when the pulse stops at the edge. Calculated probabilities.",color=gray,fontsize=10)
fig.savefig(ROOT/'chirp.png',dpi=180)
