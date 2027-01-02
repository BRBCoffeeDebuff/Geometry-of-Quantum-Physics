"""A binary interference measurement and the phase convention it needs."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
v=read("returnarm-data")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.9,3.85),layout="constrained")
x=[100*float(r["higher"]) for r in v]
for key,c,label in [("absolute",orange,"Conservative ceiling"),("aligned",blue,"Best at exact phase")]:
    ax.plot(x,[100*float(r[key]) for r in v],c=c,lw=2,label=label)
ax.set(xlabel="Weight in higher rotations (%)",ylabel="Bright output (%)",title="One controlled 75/25 turn",xlim=(0,100))
ax.legend(frameon=False,fontsize=9)
p=np.linspace(-np.pi,np.pi,500)
for a,c,label in [(.5,blue,"Ordinary"),(-.5,orange,"Next spin"),(1,gray,"No controlled turn")]:
    bx.plot(np.rad2deg(p),50*(1+a*np.cos(p)),c=c,lw=2,label=label)
bx.set(xlabel="Bypass phase (degrees)",ylabel="Bright output (%)",title="At exact balance, a sign can help",xlim=(-180,180),xticks=[-180,-90,0,90,180])
bx.legend(frameon=False,fontsize=9,loc="lower center")
fig.savefig(ROOT/"returnarm.png",dpi=180)
