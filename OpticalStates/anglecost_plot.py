"""40G. Exact cost can jump at the identity."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,green,blue,gray,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.7))
fig.subplots_adjust(left=.08,right=.96,wspace=.3,top=.745,bottom=.23)
fig.text(.034,.916,"The push loses its angle but keeps some phase information",fontsize=18,weight="bold")
fig.text(.034,.833,"Compare the supply needed to match photon counts with the supply needed to preserve the entire operation on two input levels.",color=gray)
data=read("anglecost-data")
def series(key):
    return np.array([float(r[key]) for r in data])
x=series("t")
for key,label,col,i in [("channel","Full operation",green,1),("counts","Number distributions",blue,0),("mean","Average gain",gray,0)]:
    a.plot(x[i:],series(key)[i:],color=col,lw=2.2,label=label,ls="--" if key=="mean" else "-")
a.plot(0,0,"o",ms=6,color=green,clip_on=False)
a.plot(0,.5,"o",ms=7,mec=green,mfc="white",mew=1.8,clip_on=False)
a.text(.023,.437,"Open limit  ½",color=green,fontsize=9.5)
a.legend(loc="upper left",frameon=False,fontsize=9.5)
a.set_title("Exact agreement",fontsize=12,weight="bold",pad=11)
a.set(xlabel="Squared push radius  t",ylabel="Mean stock in quanta",xlim=(0,1),ylim=(0,1.7))
x=np.r_[0,1,2]
b.bar(x,[1.,1+np.exp(-1),1+1.5*np.exp(-1)],color=[gray,blue,green],width=.67)
for i,y in enumerate([1.,1+np.exp(-1),1+1.5*np.exp(-1)]):
    b.text(i,y+.05,f"{y:.4f}",ha="center",weight="bold")
b.set_title("Unit push, two input levels",fontsize=12,weight="bold",pad=11)
b.set(ylabel="Quanta",xticks=x,xticklabels=["Mean gain","Counts only","Full operation"],ylim=(0,1.75))
fig.text(.034,.061,"At exactly zero push, no supply is needed. At any fixed positive error tolerance the jump disappears for small enough pushes.",color=gray,fontsize=9.8)
fig.savefig(ROOT/"anglecost.png",dpi=180)
