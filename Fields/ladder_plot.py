"""The halfway phase, a blind setting, and the shift in clock weights."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT
from ladder import invariant, spectrum, THETA, pi

ink,green,blue,orange="#172f46","#027665","#405d9d","#b14e23"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.6,6.1),gridspec_kw={"width_ratios":[.85,1.26,1.]})
fig.subplots_adjust(left=.047,right=.982,bottom=.245,top=.72,wspace=.40)
fig.text(.045,.909,"What can one more light beam reveal?",size=21,weight="bold")
fig.text(.045,.838,"The same vacuum test can hide different rates of phase rotation. A second input tests which phases add correctly.",size=12)
ax.set_title("Two inputs, two outputs",loc="left",size=12.5,weight="bold",pad=18)
ax.set(xlim=(-.3,1.44),ylim=(-.87,1.10),aspect="equal")
ax.axis("off")
for z,label,c,shift in [(1,"First input",blue,(-21,-19)),((3+4j)/5,"Second input",blue,(-66,8)),
                         ((8+4j)/np.sqrt(50),"Sum",green,(-6,8)),((2-4j)/np.sqrt(50),"Difference",green,(4,-7))]:
    pt=(np.real(z),np.imag(z))
    ax.annotate("",xy=pt,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",lw=2.25,color=c,mutation_scale=15))
    ax.annotate(label,xy=pt,xytext=shift,textcoords="offset points",color=c,weight="bold",size=10)
for a,r in [(0,.51),(THETA,.51)]:
    t=np.linspace(a,a+THETA)
    ax.plot(r*np.cos(t),r*np.sin(t),color=ink,lw=1)
    ax.text(.61*np.cos(a+THETA/2),.61*np.sin(a+THETA/2),r"$\theta$",ha="center",va="center")
ax.text(.5,-.826,"Output angles split the difference",ha="center",size=9.5)
bx.set_title("A quarter turn can miss the error",loc="left",size=12.5,weight="bold",pad=18)
t=np.linspace(0,pi,1001)
for k,color in [(5,blue),(9,orange)]:
    p=-np.expm1(-invariant(1,t,k,.25))*.5
    bx.plot(t*180/pi,p,lw=2.4,color=color,label=f"Winding {k}")
    for u in (2*THETA,pi/2):
        bx.scatter(u*180/pi,-np.expm1(-invariant(1,u,k,.25))*.5,color=color,edgecolor="white",s=55,zorder=4)
bx.axvline(2*THETA*180/pi,ls=":",color=ink,alpha=.7)
bx.axvline(90,ls=":",color=ink,alpha=.7)
bx.set(xlabel="Relative input phase in degrees",ylabel="Probability of unequal-state signal",xlim=(0,180),ylim=(-.018,.56),xticks=[0,53.13,90,135,180])
bx.set_xticklabels(["0","53.13","90","135","180"])
bx.yaxis.set_major_formatter(PercentFormatter(1,0))
bx.legend(frameon=False,ncol=2,loc="upper center",labelcolor=ink,fontsize=9.5)
cx.set_title("Clock harmonics change",loc="left",size=12.5,weight="bold",pad=18)
n=np.arange(9)
cx.bar(n-.19,spectrum(1,1,0.,8),width=.38,label="Ordinary",color=green)
cx.bar(n+.19,spectrum(1,5,.25,8),width=.38,label="Winding 5",color=blue)
cx.set(xlabel="Harmonic of the phase clock",ylabel="Probability weight",xticks=n,ylim=(0,.44))
cx.yaxis.set_major_formatter(PercentFormatter(1,0))
cx.legend(frameon=False,loc="upper right",labelcolor=ink,fontsize=10)
for panel in [bx,cx]:
    panel.grid(axis="y",alpha=.2)
    panel.set_axisbelow(True)
fig.text(.045,.058,"Calculated examples at unit intensity. Each alternative puts 25% of the intensity in an extra winding. An ideal comparison never flags the ordinary output.",size=10.5)
fig.savefig(ROOT/"ladder.png",dpi=150)
