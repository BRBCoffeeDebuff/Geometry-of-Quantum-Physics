"""Collective test and the rotated preparations it cannot distinguish."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,green,gray,orange
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.2,4.65),layout="constrained",width_ratios=[1,1.05,1])
r=read("twodials-rotation")
t=np.array([float(x["degrees"]) for x in r])
q=np.array([float(x["raw_gap"]) for x in r])
a.plot(t,q,color=blue,lw=2.3)
a.axhline(0,color=gray,ls="--")
a.fill_between(t,q,0,where=q>0,color=blue,alpha=.2)
a.set(xlim=(-50,50),ylim=(-.25,.13),xlabel="Rotation of the two dials (degrees)",ylabel="Ideal excess over the arrow bound",xticks=[-45,-30,-15,0,15,30,45])
a.set_title("A fixed source, two axes",fontsize=12,weight="bold")
a.scatter(0,5/48,color=blue,s=40)
a.text(11,.101,"5/48",color=blue)
b.plot(t,[float(x["imitator_error"]) for x in r],color=orange,lw=2.3)
b.scatter([-45,45],[0,0],color=orange,zorder=3)
b.set(xlim=(-90,90),xticks=[-90,-45,0,45,90],xlabel="Common analyzer angle (degrees)",ylabel="Largest difference in sign probabilities")
b.set_title("An exact fit at both diagonals",weight="bold",fontsize=12)
b.text(0,.011,"One shared\narrow law",ha="center",color=orange)
r=read("twodials-test")
for name,col,label in [("common",blue,"Turn all three"),("separate",green,"Hold one fixed")]:
    p=[x for x in r if x["design"]==name]
    c.plot([float(x["efficiency"]) for x in p],[float(x["gap"]) for x in p],"o-",color=col,lw=2,label=label)
c.axhline(.01,ls="--",color=gray,label="Combined bias budget")
c.set(xlabel="Independent efficiency per receiver",ylabel="Normalized signal difference",ylim=(0,.057))
c.set_title("The price of missing a sign",fontsize=12,weight="bold")
c.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"twodials.png",dpi=180)
