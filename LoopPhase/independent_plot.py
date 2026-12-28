"""Jointly achievable accuracy and the role of sharing an error."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,ink,blue,orange,green,gray
from independent import f
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.65),gridspec_kw={"width_ratios":[1.16,1]})
fig.subplots_adjust(left=.08,right=.96,top=.72,bottom=.2,wspace=.29)
fig.text(.025,.917,"Independent records need more disturbance for the same accuracy",fontsize=17,weight="bold")
fig.text(.025,.837,"Eight equally likely arrival slots. Each observer gives a single guess. The curves are exact upper limits.",color=gray)
x=np.linspace(0,np.sqrt(.06),121)**2
a.set_title("Best mean accuracy",loc="left",weight="bold",fontsize=12,pad=12)
b.set_title("At 1% error, vary the two accuracies",loc="left",weight="bold",fontsize=12,pad=12)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.2)
    ax.tick_params(length=0,pad=7)
    ax.spines["left"].set_visible(False)
for j,(z,col) in enumerate(((1-2*x,green),(np.sqrt(1-2*x),blue))):
    y=[100*f(8,r) for r in z]
    a.plot(100*x,y,color=col,lw=2.5)
    a.scatter([1],[100*f(8,.98**(1/(1+j)))],s=42,color=col,zorder=5)
a.set(xlim=(0,6),ylim=(10,51))
a.set_xlabel("Neighboring fringe error (%)",labelpad=9)
a.set_ylabel("Correct guesses (%)")
a.text(2.75,42,"Shared answer",color=green,weight="bold")
a.text(3.2,27,"Independent errors",color=blue,weight="bold")
a.axvline(1,color=gray,ls=":",lw=1,zorder=0)
r=.98**((1+np.cos(np.linspace(0,np.pi,141)))/2)
q=[100*f(8,z) for z in r]
y=[100*f(8,min(1.,.98/z)) for z in r]
b.fill_between(q,12.5,y,color=blue,alpha=.11)
b.plot(q,y,color=blue,lw=2.5)
b.set_xticks([12.5,15,17.5,20,22.5,25])
b.set_yticks([12.5,15,17.5,20,22.5,25])
b.set(xlim=(12.35,26.5),ylim=(12.3,26.7))
b.set_xlabel("Observer A correct (%)",labelpad=9)
b.set_ylabel("Observer B correct (%)")
for z,col in ((.98,green),(np.sqrt(.98),blue)):
    h=100*f(8,z)
    b.scatter([h],[h],s=55,color=col,zorder=5)
b.text(24.98,25.35,"Both 25.69%",color=green,weight="bold",ha="right")
b.text(20.97,20.18,"Both 21.53%",color=blue,weight="bold",ha="right")
b.text(13.15,13.7,"Independent reports",color=blue)
fig.savefig(ROOT/"independent.png",dpi=180)
