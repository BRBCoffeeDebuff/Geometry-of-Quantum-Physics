"""40B. Exact operator and single transition are two different tests."""
from common import read,style,ROOT,blue,orange,green,gray
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,5.55))
fig.subplots_adjust(top=.73,bottom=.235,left=.075,right=.959,wspace=.29)
fig.text(.033,.916,"What two linear probes can remove",fontsize=19,weight="bold")
fig.text(.033,.836,"Both probes push the same oscillator. Changing how their readings interfere determines which initial levels can give a signal.",color=gray)
rows=read("drive-levels")
for kind,col,name,pos in [("exact",blue,"Exact rule",-.17),("annulus",orange,"Narrow ring",.17)]:
    y=100*np.array([float(z["probability"]) for z in rows if z["kind"]==kind])
    x=np.arange(1,9)
    a.bar(x+pos,y[:8],.33,color=col,label=name)
a.set(ylim=(0,40),xticks=x,xlabel="Initial level of the sampled oscillator",ylabel="Signals per 100 trials")
a.set_title("Does the rule reject higher levels?",weight="bold",fontsize=12,pad=10)
a.legend(frameon=False,fontsize=10)
d=read("drive-data")
def joint(kind,z):
    return float(next(r["joint"] for r in d if r["kind"]==kind and r["sign"]=="1"
                 and float(r["z"])==z and float(r["budget"])==1e-4))
v=100*np.array([joint("gauss",1),joint("exact",0),joint("annulus",16),joint("ideal",0)])
assert 2<v[0]<v[1]<v[2]<v[3]
for i,val in enumerate(v):
    b.bar(i,val,.63,color=[green,blue,orange,gray][i])
    b.text(i,val+.6,f"{val:.2f}",ha="center",weight="bold")
b.set(ylim=(0,24.5),xticks=np.arange(4),xticklabels=["Gaussian\nexact","Best\nexact","Narrow\nring","Ideal\ninstruction"],
      ylabel="Joint successes per 100 photon trials")
b.set_title("Same pulse, signal and empty line",weight="bold",fontsize=12,pad=10)
fig.text(.033,.062,"The pulse occupies several wave shapes. The ideal instruction accepts level one with certainty. The single interaction cannot do so.",color=gray,fontsize=9.8)
fig.savefig(ROOT/"drive.png",dpi=180)
