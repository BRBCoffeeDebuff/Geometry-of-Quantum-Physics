"""A transverse phase twist hides on each individual frequency orbit."""
from common import ROOT,read,style,blue,orange,green,gray
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.35))
fig.subplots_adjust(left=.074,right=.963,top=.70,bottom=.167,wspace=.30)
fig.text(.043,.91,"Equal energy readings can conceal different interference",weight="bold",size=16.2)
fig.text(.043,.818,"Each pulse passes its own clock and smoothing tests. Comparing nearby shapes reveals the extra phase.",color=gray)
r=read("clock-scan")
col=lambda k:np.array([float(t[k]) for t in r])
x=col("theta")*180/np.pi
for k,l,c in [("untwisted","Ordinary",blue),("twist","Twist",orange),("alias","Faster twist",green)]:
    a.plot(x,col(k),color=c,lw=2.2 if k!="alias" else 1.6,label=l)
a.axvline(30,color=gray,ls=":",lw=1.2)
a.set(xlim=(0,90),ylim=(0,1.25),xlabel="Input angle in degrees",ylabel="Squared overlap with the 45° input")
a.legend(loc="upper center",ncol=3,frameon=False,fontsize=9)
a.set_title("A comparison at 30° misses the faster twist",size=12,pad=12)
b.plot(x,col("speed"),color=orange,lw=2.4,label="Twisted response")
b.axhline(1,color=blue,lw=2.2,label="Ordinary speed limit")
b.set(xlim=(0,90),ylim=(0,6.3),xlabel="Input angle in degrees",ylabel="State speed per radian")
b.legend(frameon=False,loc="upper left",fontsize=10)
b.set_title("The twist stretches a change of shape",size=12,pad=12)
fig.savefig(ROOT/"clock.png",dpi=180)
