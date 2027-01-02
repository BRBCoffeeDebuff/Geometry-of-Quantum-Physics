import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,green,orange
style(plt)
R=read("onesignmode-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.35),layout="constrained")
z=np.array([float(v["positive"]) for v in R if v["case"]=="pair"][:22])
a.vlines(np.arange(len(z)),.755,z,lw=1.8,color=blue)
a.scatter(np.arange(len(z)),z,s=19,c=blue)
a.scatter([0,2],z[[0,2]],s=40,c=[green,orange],zorder=4)
a.annotate("Vacuum and one",xy=(0,z[0]),xytext=(2,.896),color=green)
a.annotate("Two and three",xy=(2,z[2]),xytext=(4,.857),color=orange)
a.set(xlabel="Lower photon number of an adjacent pair",ylabel="Probability of a positive result",ylim=(.755,.913),title="Which pair gives the strongest sign?")
x=np.linspace(np.sqrt(.75),1,120)
p=(1+np.sqrt(2/np.pi)*x)/2
b.plot(p,4*x*x-3,c=blue,label="Exactly one photon")
b.plot(p,(x-x[0])/(1-x[0]),c=orange,label="Bell test fidelity")
b.axvline(.89,c=green,lw=1,ls="--")
b.annotate("89% positive",xy=(.89,.36),xytext=(.87,.11),color=green)
b.set(xlabel="Probability of a positive result",ylabel="Sharp lower bound",title="A small change in frequency matters",ylim=(-.035,1.04))
b.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"onesignmode.png",dpi=180)
