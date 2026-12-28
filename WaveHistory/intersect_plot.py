"""Two combinations, one shared difference, and the effect of finite precision."""
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from narrow import g
from join import ROOT
from intersect import A,CENTER
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.7,6.7))
fig.text(.04,.917,"Change both inputs, keep their difference",fontsize=21,weight="bold")
fig.text(.04,.837,"Add the same distant peak to both wavefunctions. It cancels in their difference, giving a second way to constrain one unknown distribution.",fontsize=11.8,color=gray)
gs=fig.add_gridspec(1,3,left=.047,right=.962,wspace=.34,width_ratios=[1.,1.,1.22],top=.68,bottom=.257)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("1   Two original waves",loc="left",weight="bold",pad=14)
b.set_title("2   Add a shared peak",loc="left",weight="bold",pad=14)
c.set_title("Upper limit for one excitation",loc="left",weight="bold",pad=14)
x=np.linspace(-4,8,500)
for ax,j in [(a,0),(b,1)]:
    u,v=g(x,2*A)+j*g(x,CENTER),g(x,-2*A)+j*g(x,CENTER)
    ax.axhline(0,color=gray,lw=.9)
    ax.plot(x,v,lw=2.6,color=orange,label="Second")
    ax.plot(x,u,lw=2.5,color=green,label="First",ls=(0,(4,2)))
    ax.plot(x,u-v,lw=2.2,color=blue,label="Difference")
    ax.set(xlim=(-4,8),ylim=(-.32,.86),xlabel="Field coordinate",xticks=[-4,0,4,8],yticks=[-.2,0,.2,.4,.6,.8])
a.set(ylabel="Amplitude before normalization")
a.text(-2.9,.715,"Second",color=orange,weight="bold")
a.text(.59,.715,"First",color=green,weight="bold")
a.text(2.85,.17,"Difference",color=blue,weight="bold",fontsize=10.1)
b.text(1.22,.733,"Shared peak",color=gray,weight="bold")
b.text(2.88,.16,"Same difference",color=blue,weight="bold",fontsize=9.5)
arr=np.genfromtxt(ROOT/'intersect-limits.csv',names=True,delimiter=',')
for center,color,label in [(np.nan,orange,"Same setup twice"),(CENTER,green,"With the shared peak")]:
    z=arr[(arr['a']==A)&(arr['width']==.125)&
       (np.isnan(arr['center']) if np.isnan(center) else (arr['center']==center))]
    c.plot(z['delta'],z['first_high'],color=color,marker='o',ms=5,lw=2.)
    c.text(.0013,z['first_high'][2]+(.017 if np.isnan(center) else -.03),label,color=color,weight="bold",fontsize=10)
c.axhline(.1,color=gray,ls='--',lw=1.)
c.text(.00495,.108,"10% target",color=gray,ha="right",fontsize=9.4)
c.set_xlim(-.00018,.00518)
c.set_ylim(0,.42)
c.set_xticks([0,.001,.002,.003,.004,.005])
c.xaxis.set_major_formatter(PercentFormatter(1,1))
c.yaxis.set_major_formatter(PercentFormatter(1,0))
c.set(xlabel="Allowed mismatch in total variation",ylabel="Central probability")
for ax in [a,b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.047,.071,"Each mixture has unknown weights. The central band runs from −0.5 to 0.5 in vacuum RMS units. Lines connect calculated bounds for the four error budgets.",fontsize=10.7,color=gray)
fig.savefig(ROOT/"intersect.png",dpi=160)
