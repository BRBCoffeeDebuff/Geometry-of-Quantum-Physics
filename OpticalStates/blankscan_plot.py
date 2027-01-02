"""52Q. Raw control fringe and uniform bound."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,blue,orange,green,gray,style

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),layout="constrained")
u=np.linspace(0,1,900)
a.plot(u,50+37.5*np.cos(24*np.pi*u),color=orange,label="Shifted by six")
a.axhline(87.5,color=green,label="Target")
a.scatter(np.arange(13)/12,np.full(13,87.5),color=blue,zorder=5,label="12-step checks")
a.axhline(50,color=orange,ls="--",label="Shifted average")
a.set(xlabel="Shared phase (turns)",ylabel="Bright results (%)",title="A grid can miss every valley",ylim=(0,105))
a.legend(framealpha=.97,ncol=2,fontsize=9,loc="lower center")
r=read("blankscan-data")
b.plot([int(i["N"]) for i in r],[float(i["calibrated"]) for i in r],color=blue,label="Surviving mixtures of opposite orders")
b.axhline(.75,color=green,label="Ideal pair")
b.axhline(.5625,color=orange,label="Nearest competitor with a blank")
b.hlines(.562,79.5,103,color=gray,ls="--",label="Large-spin bound")
b.set(xlabel="Twice the spin",ylabel="Interference score",title="One continuous angle, used twice",ylim=(0,.84),xlim=(0,103))
b.legend(framealpha=.98,loc="lower center",fontsize=9)
fig.savefig(ROOT/"blankscan.png",dpi=180)
