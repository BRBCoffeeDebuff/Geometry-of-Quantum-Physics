"""31Z. Two projections of the attainable region of silent trials."""
from common import ROOT,read,style,blue,green,gray,orange,ink
import numpy as np
import matplotlib.pyplot as plt

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,6.2))
fig.subplots_adjust(left=.085,right=.97,top=.72,bottom=.245,wspace=.28)
fig.text(.035,.923,"What can the same classical pulse source explain?",size=16,weight="bold")
fig.text(.035,.849,"Four slots, independent shutters and Poisson detection. Brightness and shape can change between launches.",color=gray)
def lines(z):
    rows=[r for r in read("region-curve") if float(r["z"])==z]
    return [100*np.array([float(r[k]) for r in rows]) for k in ("dim","low","flat","high")]

x,y,f,h=lines(.8)
a.fill_between(x,y,h,color="#d9eee8")
a.plot(x,y,color=green,lw=2.4,label="Lowest classical rate")
a.plot(x,x,color=gray,lw=1.3,ls="--",label="Same quiet rate")
a.set(xlim=(81,86),ylim=(81,88),xlabel="Uniform dimming quiet rate (%)",ylabel="Shutter quiet rate (%)")
a.set_title("80% blocked   /   near the single photon",weight="bold",loc="left",size=12,pad=14)
a.text(81.25,87.15,"Classical mixtures",color=green,weight="bold")
for row,label,dx,dy in zip(read("region-line"),("Single photon","10% together","10% apart"),(.24,-1.36,-1.36),(-.13,.62,-.80)):
    u,v=100*float(row["dim"]),100*float(row["mask"])
    a.scatter(u,v,s=42,color=orange,zorder=5)
    a.text(u+dx,v+dy,label,color=orange,fontsize=9.5)
a.vlines(84,84,85.23035,lw=2,color=orange)
a.text(84.2,84.6,"1.23 points",color=orange,fontsize=9.5)
a.legend(frameon=False,ncol=2,loc="lower center",bbox_to_anchor=(.5,-.29),fontsize=9.2)
x,y,f,h=lines(.5)
b.fill_between(x,y,h,color="#d9eee8")
b.plot(x,y,color=green,lw=2.4,label="Mixtures allowed")
b.plot(x,f,color=blue,lw=1.9,ls="--",label="Fixed brightness")
for r in read("region-points"):
    if float(r["z"])==.5:
        b.scatter(100*float(r["dim"]),100*float(r["mask"]),s=8,color=green,alpha=.5,edgecolors="none")
b.scatter(12.5,18.9453125,color=orange,s=42,zorder=5)
b.annotate("Two brightness levels",xy=(12.5,18.9453),xytext=(2,55),
           arrowprops=dict(arrowstyle="->",color=orange),color=orange,fontsize=10)
b.set_title("50% blocked   /   why mixtures matter",weight="bold",loc="left",size=12,pad=14)
b.set(xlim=(0,100),ylim=(0,100),xlabel="Uniform dimming quiet rate (%)",ylabel="Shutter quiet rate (%)")
b.legend(frameon=False,ncol=2,loc="lower center",bbox_to_anchor=(.5,-.29),fontsize=9.2)
fig.text(.035,.04,"The shaded region assumes a calibrated counter. A detector with a random threshold can reproduce all three orange points on the left.",color=gray,size=10)
fig.savefig(ROOT/"region.png",dpi=180)
