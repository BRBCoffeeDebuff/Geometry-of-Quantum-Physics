"""46N. Exposed delay points and the cost of crowding a short arc."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,green,orange,gray,blue
from arcaddress import arc
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.95))
Y=arc(4)
xy=Y[:,1]
middle=(Y[:,0]+Y[:,2])/2
a.fill(np.r_[0,Y[0],0],np.r_[0,Y[1],0],color=blue,alpha=.055)
a.plot(*arc(101),lw=2,color=blue)
a.plot(*Y[:,[0,2]],ls='--',lw=1.4,color=gray)
a.scatter(*Y,c=blue,s=62,zorder=5)
for i,(u,v) in enumerate(Y.T):
    a.text(u+.05,v+.03,'ABCD'[i],color=blue,weight="bold")
a.scatter(*middle,c=orange,s=55,zorder=6)
a.annotate("Half to A, half to C",xy=middle,xytext=(.03,.26),color=orange,fontsize=10,
           arrowprops=dict(arrowstyle="->",color=orange))
a.annotate("Whole to B",xy=xy,xytext=(.71,.88),color=blue,fontsize=10,
           arrowprops=dict(arrowstyle="->",color=blue))
a.scatter(0,0,c=gray,s=45)
a.text(.04,.05,"Unobserved exit",color=gray,fontsize=10)
a.set(aspect='equal',xlabel="First delay, in quarter turns",ylabel="Second delay, in quarter turns",
      xlim=(-.035,1.15),ylim=(-.035,1.14))
a.set_title("Two coordinates identify the recipient",fontsize=12,weight="bold",loc="left")
q=[r for r in read('arcaddress-data') if int(r['profile'])==0]
d=[int(i['d']) for i in q]
for k,c,lab in [('miss',blue,'All paths with a reference'),('two_path',orange,'Known faulty path and neighbor')]:
    b.loglog(d,[float(i[k]) for i in q],lw=2.5,c=c,label=lab)
b.axhline(.0002,c=gray,ls=":",lw=1.3)
b.text(18,.00028,"Example bias",fontsize=10,c=gray)
b.set(xlim=(3,64),ylim=(1.e-9,.1),xlabel="Number of paths",ylabel="Failure probability from wrong routing")
b.set_xticks([3,4,8,16,32,64],labels=['3','4','8','16','32','64'],minor=False)
b.set_xticks([],minor=True)
b.legend(frameon=False,loc="lower left",fontsize=9.7)
b.set_title("Neighboring assignments get hard to tell apart",loc="left",weight="bold",fontsize=11.7)
fig.tight_layout(pad=1.4,w_pad=2.)
fig.savefig(ROOT/"arcaddress.png",dpi=180)
