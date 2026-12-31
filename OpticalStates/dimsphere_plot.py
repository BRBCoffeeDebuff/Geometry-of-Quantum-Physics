"""46G. Normalization is decisive only on the dim side."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,gray,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.85))
d=read("dimsphere-data")
x=np.array([float(i['t']) for i in d])
for k,name,c,ls in [('vacuum','Blank',blue,'-'),('alternative','Mixture chosen for each strength',orange,'--')]:
    a.plot(x,100*np.array([float(i[k]) for i in d]),lw=2.6,color=c,ls=ls,label=name)
a.axvline(2,color=gray,lw=1,ls=':')
a.annotate("Exact agreement",xy=(2.65,7.06),xytext=(2.15,35),
           arrowprops=dict(arrowstyle="->",color=gray),fontsize=10)
a.set(xlim=(0,4),ylim=(0,100),xlabel="Total squared reference amplitude",ylabel="Joint quiet probability (%)")
a.set_title("The blank loses its unique signature",loc="left",fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=10)
for s,c,lab in [(0,blue,'Includes the blank'),(2,green,'Starts at two excitations')]:
    t=np.linspace(1.8,5,250)
    b.plot(t,np.maximum(1,(s+2)/t),lw=2.6,ls="-" if s==2 else "--",color=c,label=lab)
    rows=[r for r in read("dimsphere-cases") if int(r['d'])==2 and int(r['s'])==s and float(r['t'])<5]
    b.scatter([float(r['t']) for r in rows],[float(r['raw_trace']) for r in rows],c=c,s=25,zorder=5)
b.axhline(1,color=gray,lw=.9,ls=':')
b.text(1.91,.925,"Normalized",c=gray,fontsize=10)
b.legend(frameon=False,fontsize=10)
b.set(xlim=(1.8,5),ylim=(.875,2.3),xlabel="Total squared reference amplitude",ylabel="Total weight of the proposed mixture")
b.set_title("A false match can cost too much weight",loc="left",fontsize=12,weight="bold")
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"dimsphere.png",dpi=180)
