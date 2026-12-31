"""Opposite probes calibrate, but do not determine, the response to one excitation."""
import numpy as np
from matplotlib import pyplot as plt
from join import ROOT
from shadow import phi
from paired_design import A,LIMIT
from four import response
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(k):
    return np.genfromtxt(ROOT/("paired-"+k+".csv"),delimiter=",",names=True,dtype=None,encoding="utf8")
fig=plt.figure(figsize=(15.8,6.8))
fig.text(.04,.917,"Two pulses constrain a third reading",fontsize=21,weight="bold")
fig.text(.04,.834,"Calibrate the meter with opposite weak pulses. Then ask how it could respond to a single excitation, using the same quantum measurement.",fontsize=11.8,color=gray)
gs=fig.add_gridspec(1,3,left=.046,right=.966,wspace=.36,width_ratios=[1.,1.15,1.19],top=.68,bottom=.265)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("Calibration at full efficiency",loc="left",weight="bold",pad=14,fontsize=11.7)
b.set_title("Two compatible meters",loc="left",weight="bold",pad=14)
c.set_title("What the pulses guarantee",loc="left",weight="bold",pad=14)
x=np.linspace(-4,4,400)
for s,col,label in [(1,green,'Positive'),(-1,orange,'Negative')]:
    a.plot(x,phi(x-2*s*A),color=col,lw=2.7,label=label)
a.set(xlim=(-4,4),ylim=(0,.51),xlabel="Signed reading",ylabel="Probability density")
a.legend(ncol=2,loc="upper center",frameon=False,fontsize=9)
bins=read("bins")
z=bins[(bins['xi']==1)&(bins['left']<4.2)]
x=z['left']+.01
for col,key,name in [(green,'target_low','Lower score'),(orange,'target_high','Higher score')]:
    b.plot(x,z[key]/.02,label=name,color=col,lw=2.35)
b.plot(x,2*phi(x)*x*x,color=ink,lw=1.65,ls='--',label="Usual prediction")
b.set(xlim=(0,4.2),ylim=(0,.85),xlabel="Absolute reading for one excitation",ylabel="Probability density")
b.legend(frameon=False,fontsize=9.1,loc="upper right")
env=read("envelope")
trials=read("test")
c.axvline(LIMIT,ls='--',color=orange,lw=1.6)
c.text(LIMIT-.002,1.79,'Comparison\n0.7186',ha='right',va='top',color=orange,fontsize=9)
for i,eff in enumerate((1.,.95,.90)):
    row=env[(env['a']==A)&(env['xi']==eff)&(env['step']==.001)][0]
    c.plot([row['lower'],row['upper']],[-i,-i],lw=8,color='#abcdd1',solid_capstyle='butt',
           label="Compatible range" if i==0 else None)
    c.scatter([response(eff)],[-i],color=ink,s=44,zorder=4,label="Usual mean" if i==0 else None)
    c.scatter([trials['bound'][i]],[-i],color=blue,s=79,marker='>',zorder=4,label="99% lower limit" if i==0 else None)
c.set(ylim=(-2.55,1.85),xlim=(.64,.817),yticks=[-2,-1,0],yticklabels=['90%','95%','100%'],
      xlabel='Mean four-axis score',ylabel='Meter efficiency')
c.legend(loc="upper right",frameon=False,fontsize=9)
for ax in [a,b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.046,.077,"The bars use exact calibration probabilities in fine bins. The triangles use two million simulated trials per setting. A meter that knows the source label can escape.",fontsize=10.7,color=gray)
fig.savefig(ROOT/"paired.png",dpi=160)
