import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,green,blue,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.2),layout="constrained")
data=read("randomdial-data")
t=np.linspace(0,1,701)
for k,col,label in [(1,blue,"One turn"),(7,orange,"Seven turns")]:
    a.plot(t,(5+4*np.cos(k*2*np.pi*t))/9,c=col,lw=2,label=label)
ticks=np.arange(7)/6
a.scatter(ticks,(5+4*np.cos(2*np.pi*ticks))/9,c=green,zorder=5,label="Dial checks")
a.set(xlim=(-.025,1.025),ylim=(0,1.06),xlabel="Time in reference cycles",ylabel="Return probability",title="The dial misses six extra turns")
a.legend(ncol=3,frameon=False,fontsize=9,loc="lower center",bbox_to_anchor=(.5,-.33))
r=[v for v in data if v["case"]=="drift"]
x=[float(v["value"])/np.pi for v in r]
for key,col,label in [("wrong",orange,"Actual error"),("cap",blue,"Bound if steps add"),("dark",green,"Reference events")]:
    b.loglog(x,[float(v[key]) for v in r],"o-",ms=4,label=label,c=col)
b.set(xlabel="Fraction of a cycle with a changed drive",ylabel="Probability",ylim=(5e-9,3),title="When equal time steps act differently")
b.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"randomdial.png",dpi=180)
