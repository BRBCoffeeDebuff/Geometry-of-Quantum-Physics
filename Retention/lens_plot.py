"""Angle changes and the inferred hidden lapse perturbation."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, ink, green, gray, blue, orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.85))
fig.subplots_adjust(left=.084,right=.966,bottom=.22,top=.723,wspace=.30)
fig.text(.041,.92,"A second launch speed reveals the missing clock rate",weight="bold",size=16)
fig.text(.041,.839,"Change the interior and compare exit positions. Light alone misses the change. A massive probe at 0.8 c responds.",color=gray)
rows = read("lens-angle")
def track(alpha,k):
    return np.array([float(r[k]) for r in rows if float(r["alpha"])==alpha])
x = track(0.,"impact")
y = (track(.0001,"massive")-track(0.,"massive"))*1e6
a.plot(x,y,color=blue,lw=2.5,label="Massive probe")
a.plot(x,(track(.0001,"light")-track(0.,"light"))*1e6,color=orange,ls="--",lw=2.3,label="Light")
a.axvspan(.86,1,color=gray,alpha=.12)
a.set_title("Change in swept angle",size=12,weight="bold",loc="left",pad=12)
a.set(xlim=(0,1),ylabel="Angular difference (microradians)",xlabel="Sine of the launch angle")
a.legend(frameon=False,fontsize=9.8,loc="upper left")
a.scatter(.55,1e6*float(read("lens-test")[0]["signal"]),color=blue,s=35)
r = [r for r in read("lens-rounded") if r["speed"]=="0.8"]
x,y,u,v = [np.array([float(q[k]) for q in r]) for k in ("radius","true","baseline","rounded")]
b.axhline(0,color=gray,lw=.8)
b.plot(x,1e6*(y/u-1),color=green,lw=2.5,label="Actual change")
b.plot(x[::4],1e6*(v/u-1)[::4],"o",mfc="white",color=blue,ms=5,mew=1.4,label="From rounded angles")
b.set_title("Reconstruction using both speeds",size=12,weight="bold",loc="left",pad=12)
b.set(xlim=(.15,.9),ylim=(-46,59),ylabel="Clock rate change (parts per million)",xlabel="Areal radius in the changed body")
b.legend(frameon=False,loc="upper left",fontsize=9.65,ncols=2,columnspacing=1.)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.18)
fig.text(.041,.051,"Angles are rounded to one microradian before reconstruction. Grazing paths in the shaded interval never enter the changed region.",size=9.75,color=gray)
fig.savefig(ROOT/"lens.png",dpi=180)
