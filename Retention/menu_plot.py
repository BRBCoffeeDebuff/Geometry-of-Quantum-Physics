"""A continuum of deficits tested with finitely many interrogations."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,blue,green,orange,gray,ROOT
from menu import direct,law

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,5.25))
fig.subplots_adjust(top=.728,bottom=.21,left=.078,right=.958,wspace=.31)
j,p=law(100)
a.bar(j/2,100*p,color=blue,width=.38)
a.axhline(100/99,color=gray,lw=1.2,ls="--")
a.text(25,1.085,"Equal weights",ha="center",color=gray,fontsize=9.6,
       bbox=dict(fc="white",ec="none",pad=1.8))
a.set_title("Choose one of 99 delays",weight="bold",size=12,loc="left",pad=13)
a.set(ylabel="Chance of drawing each delay (%)",xlabel="Advance in input periods",xlim=(0,50),ylim=(0,1.8))
x=np.linspace(0,6,801)
y=(1-direct(100,x*np.pi/100))/2
v=(1-np.cos(x[:,None]*np.pi/100*j).mean(axis=1))/2
b.axvspan(0,1,alpha=.09,color=gray)
b.axhline(.5,color=gray,ls="--")
b.plot(x,y,color=green,label="Sine weights",lw=2.6)
b.plot(x,v,color=orange,label="Equal weights",lw=2.)
b.set(xlim=(0,6),ylim=(0,.90),ylabel="Alarm probability",xlabel="Shortfall from one unit (%)")
b.legend(frameon=False,fontsize=10,ncols=2,loc="upper center")
b.set_title("Phase errors just beyond the tolerance",weight="bold",size=12,loc="left",pad=13)
b.scatter([1.5],[y[200]],color=green)
b.annotate("Equal weights fall below ½",xy=(2.47,.438),xytext=(2.35,.23),fontsize=9.7,
           arrowprops=dict(arrowstyle="->",color=orange),color=orange)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.17)
fig.text(.041,.916,"A finite clock can check a bounded energy sector",weight="bold",size=16)
fig.text(.041,.834,"Every deficit from 1% to 100% gives at least an even chance of an alarm with the ideal sine schedule.",color=gray)
fig.text(.041,.039,"The half-period clock cannot distinguish three energy units from one. The separate input test limits the scope of the conclusion.",color=gray,fontsize=9.8)
fig.savefig(ROOT/"menu.png",dpi=180)
