"""Calibration against a stretched pulse and the positive sign condition."""
from common import read,style,ink,green,gray,blue,orange,ROOT
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.95))
fig.subplots_adjust(top=.76,bottom=.18,left=.08,right=.96,wspace=.33)
fig.text(.04,.91,"What changes when every frequency rises by 10%?",fontsize=17,weight='bold',color=ink)
def values(x,k):
    return np.array([float(r[k]) for r in x])
d=[r for r in read("doppler-data") if float(r["a"])==.8]
S=values(d,"S")
for key,color,name in [("velocity",gray,"Speed bound"),("signed",orange,"Both signs"),("W",green,"Positive and zero")]:
    b.loglog(S,values(d,key),color=color,label=name,ls="--" if key=="velocity" else "-",lw=2,marker="o",ms=3.7)
b.set(xlabel="Longest wait",ylabel="Four-copy contrast",xlim=(25,800),ylim=(1.e-10,.35))
b.legend(frameon=False,loc="upper right",fontsize=10)
b.set_title("Can zero sit between two steps?",weight='bold',pad=12,color=ink,fontsize=12.5)
def pdf(x):
    y=-.8*np.minimum(0,x-np.log(3))
    return .8*y**2*(y-3)**2*np.exp(-y)/6
q=np.linspace(-9,1.32,600)
for h,color,name in [(0.,blue,"Original pulse"),(np.log(1.1),orange,"Scaled pulse")]:
    a.plot(q,pdf(q-h),color=color,lw=2,label=name)
a.set(xlabel="Log of frequency relative to the reference",ylabel="Probability per unit log frequency",
      xlim=(-9,1.4),ylim=(0,.28))
a.axvspan(-1,-1+np.log(1.1),color=gray,alpha=.25)
a.text(-2.5,.20,"One interval",ha="center",color=gray,fontsize=10)
a.annotate("",(-.955,.15),(-2.5,.186),arrowprops=dict(arrowstyle="->",color=gray))
a.legend(frameon=False,loc="upper left",fontsize=10)
a.set_title("A scale change becomes a translation",weight='bold',pad=12,color=ink,fontsize=12.5)
fig.savefig(ROOT/"doppler.png",dpi=180)
