"""An accurate forecast on empty input can coexist with complete failure on two."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.95,5.35))
fig.subplots_adjust(left=.082,right=.97,top=.758,bottom=.20,wspace=.31)
fig.suptitle("A known output is easier to certify than a whole device",x=.028,y=.966,ha="left",weight="bold",fontsize=17)
t=read("minimum-ladder")
def col(k):
    return np.array([float(r[k]) for r in t])
x=col("excess")
u=100*float(read("minimum-test")[0]["ideal"])
a.set_xscale("log")
grid=np.geomspace(9e-7,.007,401)
angle=np.arcsin(np.sqrt(u/100))
margin=np.arcsin((np.hypot(1,.24)+.24)*np.sqrt(grid))
a.fill_between(grid,100*np.sin(angle-margin)**2,100*np.sin(angle+margin)**2,color=blue,alpha=.17,label="Certified range")
a.plot(x,100*col("lit"),"o-",color=blue,ms=5,label="Example device")
a.axhline(u,color=green,ls="--",lw=1.3,label="Ideal squeeze")
a.set(xlim=(.9e-6,.007),ylim=(-.1,7.7),xlabel="Excess photons on empty input",ylabel="Launches with light (%)")
a.set_title("A    Empty input",loc="left",weight="bold",pad=13)
a.legend(frameon=False,loc="upper left",fontsize=10)
b.loglog(x,col("two_mean"),"o-",color=orange,ms=6,label="Example device")
b.axhline(2,ls="--",lw=1.3,color=green,label="Ideal squeeze")
b.set(xlim=(.9e-6,.007),ylim=(1,5e6),xlabel="Excess photons on empty input",ylabel="Photons after undoing the squeeze")
b.set_title("B    Two photons in",loc="left",weight="bold",pad=13)
b.text(.95,.80,"All outputs miss\nthe target of two",transform=b.transAxes,ha="right",va="top",color=orange,fontsize=11)
b.text(2e-6,3.3,"Ideal output",color=green,fontsize=10)
for ax in [a,b]:
    ax.grid(which="major",alpha=.16)
fig.text(.028,.04,"Each dot represents a different device with exactly the same mean field response. The large errors require a growing supply of energy.",fontsize=10,color=gray)
fig.savefig(ROOT/"minimum.png",dpi=180)
