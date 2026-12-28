"""30K. Energy sharing and the relative time of two outgoing continua."""
from common import ROOT,read,style,ink,blue,green,orange,gray
from width import amplitude
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.7))
v=np.linspace(0,1,801)
t=np.linspace(-260,260,2601)
b.axvspan(-50,50,color="#d7ebe5")
for j,col,name in ((1,green,"One half-wave"),(8,orange,"Eight half-waves")):
    a.plot(5+.02*v,np.sin(np.pi*j*v),color=col,lw=2,label=name)
    b.plot(t,2*np.pi*.02*abs(amplitude(2*np.pi*.02*t,j))**2,color=col,lw=2)
a.legend(loc="lower left",frameon=False,ncol=2,fontsize=10)
a.set(xticks=np.linspace(5,5.02,5),xticklabels=["5.000","5.005","5.010","5.015","5.020"],
      xlabel="Energy gained by the meter in units of B",ylabel="Amplitude relative to peak",
      ylim=(-1.48,1.16),yticks=[-1,-.5,0,.5,1])
a.set_title("Two shapes in the same payment band",loc="left",fontweight="bold",pad=13)
b.set(xlabel=r"Relative time in units of $\tau$",ylabel=r"Probability density per $\tau$",
      xlim=(-260,260),ylim=(0,.0195),xticks=[-200,-100,0,100,200])
b.set_title("One time window sees them differently",loc="left",fontweight="bold",pad=13)
b.text(0,.0177,"Gate",ha="center",color=ink)
d=next(z for z in read("width-data") if z["modes"]=="8" and z["M"]=="2")
b.text(89,.014,"Inside gate",color=ink)
b.text(89,.012,f'{float(d["first"]):.2%}',color=green,fontweight="bold")
b.text(89,.010,f'{float(d["highest_mode"]):.2%}',color=orange,fontweight="bold")
fig.subplots_adjust(left=.068,right=.978,wspace=.29,top=.86,bottom=.17)
fig.savefig(ROOT/"width.png",dpi=180)
