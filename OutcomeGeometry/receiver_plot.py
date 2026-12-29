"""How a symbol can hide an average, and how to test it."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,blue,orange,green,read

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.6,4.8))
fig.subplots_adjust(left=.08,right=.97,top=.755,bottom=.17,wspace=.30)
fig.suptitle("Can one symbol hide two different amounts?",x=.025,y=.964,ha="left",
             weight="bold",fontsize=17)
x = np.linspace(0,4.2,301)
one,two = x*np.exp(-x),x*x/2*np.exp(-x)
for y,c,name in [(one,blue,"One"),(two,green,"Two"),((one+two)/2,orange,"Either hidden symbol")]:
    a.plot(x,100*y,c=c,lw=2.35,label=name)
a.legend(frameon=False,fontsize=9,loc="upper right")
a.set(ylabel="Chance of this symbol (%)",xlabel="Brightness in action units",ylim=(0,43),xlim=(0,4.2))
a.plot(2,200*np.exp(-2),"o",color=orange)
a.annotate("A perfect tie",(2,200*np.exp(-2)),(1.2,9),arrowprops=dict(arrowstyle="->"))
a.set_title("A    Launch waves of known brightness",loc="left",weight="bold",pad=12)
q = np.linspace(0,1,301)
for y,c in [(q,blue),(q**2,green),((q+q**2)/2,orange)]:
    b.plot(q,100*y,c=c,lw=2.35)
d = read("receiver-test")[0]
for tag,c,offset in [('ideal',blue,(-47,6)),('hidden',orange,(8,-8))]:
    p = 100*float(d[tag])
    b.plot(.5,p,'o',color=c)
    b.annotate(f"{p:g}%",(.5,p),offset,textcoords="offset points",color=c,weight="bold")
b.set(xlabel="Fraction inside the group",ylabel="No reports outside the group (%)",xlim=(0,1),ylim=(0,103))
b.set_title("B    Launch a pulse matched to a symbol",loc="left",weight="bold",pad=12)
fig.savefig(ROOT/"receiver.png",dpi=180)
