"""50I. The wrong triple coefficient sends the probability below zero."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray,green
style(plt)
data=read("trineforce-zero")
def v(k):
    return np.array([float(r[k]) for r in data])
fig,a=plt.subplots(figsize=(8.8,4.2),layout="constrained")
a.axhspan(-1.,0,color=orange,alpha=.10)
a.axhline(0,c=gray,lw=1)
for key,c,label,ls in [("below",orange,"15% smaller","--"),("above",green,"15% larger",":"),("rate",blue,"Forced third moment","-")]:
    a.plot(v("shift")*180/np.pi,1000*v(key),color=c,lw=2,ls=ls,label=label)
a.set(xlim=(-15,15),ylim=(-.74,3.2),xlabel="Turn of one reader’s dial (degrees)",ylabel="Expected all-plus records per 1,000")
a.set_title("A probability can touch zero, but cannot cross it",fontsize=12,weight="bold")
a.legend(frameon=False,loc="upper center",fontsize=9)
a.text(0,-.60,"Impossible region",color=orange,ha="center",fontsize=9)
fig.savefig(ROOT/"trineforce.png",dpi=180)
