import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,blue,green,orange,style
import numpy as np

style(plt)
r=read("phasebridge-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.15),layout="constrained")
for t,c,lab in [(1,orange,"Angular diffusion"),(0,blue,"Random phase jumps")]:
    v=[u for u in r if u["case"]=="curve_"+str(t)]
    phi=np.degrees([float(u["index"]) for u in v])
    a.plot(phi,[float(u["value"]) for u in v],lw=2.7,color=c,label=lab)
a.scatter(phi[::10],[float(u["comparison"]) for u in v[::10]],facecolor="white",
          edgecolor=blue,zorder=4,label="Minimum and Gaussian")
a.set(xlabel="Angle between end values (degrees)",ylabel="Length of mean at midpoint",
      xticks=[0,45,90,135,180],title="Two laws predict the same average")
a.legend(frameon=False,loc="lower left")
x=np.linspace(-2.4,2.4,1201)
b.plot(x,np.exp(-x*x)/np.sqrt(np.pi),c=blue,lw=2.1,label="Gaussian")
j=np.linspace(-.992,.992,401)
b.plot(j,1/(np.pi*np.sqrt(1-j*j)),c=green,lw=2.1,label="Fixed radius")
for sign in [1,-1]:
    b.fill_between(x,0,np.exp(-x*x)/np.sqrt(np.pi),where=sign*x>1,color=orange,alpha=.32)
    b.axvline(sign,color=green,ls=":",lw=1)
b.set(xlabel="One component in units of the circle radius",ylabel="Probability density",
      ylim=(0,1.36),title="Only one can cross the radius")
b.legend(frameon=False)
b.text(0,.81,"15.73% outside\nfor the Gaussian",ha="center",color=orange)
fig.savefig(ROOT/"phasebridge.png",dpi=180)
