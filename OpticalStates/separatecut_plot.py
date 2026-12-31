"""50E. The angle step shrinks faster than the number of links grows."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray
style(plt)
r=read("separatecut-data")
k=np.array([int(t["steps"]) for t in r])
y=np.array([float(t["early"]) for t in r])
fig,a=plt.subplots(figsize=(8.6,4.1),layout="constrained")
a.loglog(k,y,c=blue,lw=2,marker="o",label="Separated readers, upper bound")
a.loglog(k,np.pi**2/(64*k),c=gray,lw=1.5,ls=":",label="Large-chain estimate")
a.axhline(1/16,c=orange,ls="--",label="One decoder, achievable")
a.set(xlabel="Number of links through half a turn",ylabel="Possible early classical fraction")
a.set_title("A finer chain leaves less room for a classical record",fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"separatecut.png",dpi=180)
