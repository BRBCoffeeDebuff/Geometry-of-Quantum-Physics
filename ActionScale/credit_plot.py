"""Causal past credit and the energy price of approaching the infimum."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,5.05))
fig.subplots_adjust(left=.084,right=.965,top=.726,bottom=.18,wspace=.34)
fig.text(.05,.91,"How much of a pulse is safe to count before the future is known?",weight="bold",size=17)
fig.text(.05,.82,"The signed field ends at time 2. A future wave can still reduce the final action. The closest continuations cost more and more energy.",color=gray)
col=lambda rows,k:np.array([float(u[k]) for u in rows])
r=read("credit-data")
x=col(r,"t")
y=col(r,"credit")/col(r,"total")
a.axvspan(0,2,color=blue,alpha=.08,lw=0)
a.axhline(1,ls="--",lw=1,color=gray)
a.plot(x,y,color=blue,lw=2.7)
a.scatter([2],[y[200]],c=orange,s=48,zorder=3)
a.annotate("92.15% at the end",xy=(2,y[200]),xytext=(2.8,.69),color=orange,
           arrowprops=dict(arrowstyle="->",color=orange))
a.text(1,.12,"Pulse on",ha="center",color=blue)
a.text(4,.12,"Silence",ha="center",color=gray)
a.yaxis.set_major_formatter(PercentFormatter(1))
a.set(xlim=(0,6),ylim=(0,1.08),xlabel="Time along the measured history",ylabel="Fraction of the isolated action")
a.set_title("Guaranteed amount from the past",pad=11,size=12)
r=read("credit-energy")[:-1]
b.plot(col(r,"extra_action"),col(r,"energy_after"),marker="o",lw=2.2,color=orange)
b.set(xscale="log",xlabel="Excess above the action infimum",ylabel="Energy sent after time 2",ylim=(0,1.24))
b.invert_xaxis()
b.annotate("Closer to the infimum",xy=(.000066,1.04),xytext=(.065,1.04),color=ink,
           arrowprops=dict(arrowstyle="->",color=ink),va="center")
b.set_title("One family of finite-energy continuations",pad=11,size=12)
fig.savefig(ROOT/"credit.png",dpi=180)
