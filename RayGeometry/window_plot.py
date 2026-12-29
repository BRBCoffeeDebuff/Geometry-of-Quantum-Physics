"""A threshold at silence and a loss of fidelity from false herald reports."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,5.5))
fig.subplots_adjust(left=.077,right=.966,top=.701,bottom=.18,wspace=.30)
fig.text(.045,.91,"Finite accuracy leaves a gap near silence",size=16.3,weight="bold")
fig.text(.045,.818,"A tiny dead zone can remove the derivative. With false flags, choosing the weakest pulse can also hurt.",color=gray)
x=np.linspace(0,6,401)
a.plot(x,x,lw=2.4,color=blue,label="Ordinary")
a.plot(x,np.maximum(x-1.,0),lw=2.4,color=orange,label="Threshold")
a.axvline(1,color=gray,ls=":")
a.set(xlabel="Input amplitude / threshold",ylabel="Output amplitude / threshold",ylim=(-.2,6.3),xlim=(0.,6))
a.set_title("The threshold can be arbitrarily small",size=12,pad=12)
a.legend(loc="upper left",frameon=False,fontsize=10)
for m,k,c,l in [(2,"ideal",blue,"2 modes, ideal flag"),(2,"given_flag",orange,"2 modes, imperfect"),(8,"given_flag",green,"8 modes, imperfect")]:
    r=[v for v in read("window-scan") if int(v["m"])==m]
    col=lambda name:np.array([float(v[name]) for v in r])
    b.semilogx(col("r"),col(k),lw=2.2,color=c,label=l)
b.set(xlabel="Chosen pulse amplitude",ylabel="Guaranteed fidelity among flagged states",ylim=(-.04,1.08))
b.set_title("Each radius uses its specified calibration",size=12,pad=12)
b.legend(loc="lower center",frameon=False,fontsize=9)
fig.savefig(ROOT/"window.png",dpi=180)
