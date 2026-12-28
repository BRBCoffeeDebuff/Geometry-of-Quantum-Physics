"""Where Gaussian calibration leaves a hidden choice."""
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from join import ROOT
from narrow import g,area,HALF
ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.6,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig=plt.figure(figsize=(15.8,6.8))
fig.text(.04,.917,"How narrow is the narrowest calibration pulse?",fontsize=21,weight="bold")
fig.text(.04,.834,"Two rules agree on every displaced pulse of width one or more. Both obey the distance limit. They disagree sharply on the first excited state.",fontsize=11.8,color=gray)
gs=fig.add_gridspec(1,3,left=.05,right=.966,wspace=.37,width_ratios=[1.,1.12,1.1],top=.68,bottom=.265)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("Ordinary calibration pulses",loc="left",weight="bold",pad=14)
b.set_title("One excitation",loc="left",weight="bold",pad=14)
c.set_title("A narrower pulse reveals it",loc="left",weight="bold",pad=14)
x=np.linspace(-5,5,401)
for j,m in enumerate((-1.9,0.,1.9)):
    a.plot(x,g(x,m)**2,color=blue,lw=2.7,label="Born rule" if j==0 else None)
    a.plot(x,g(x,m)**2,color=orange,ls=(0,(3,3)),lw=2,label="Alternative" if j==0 else None)
a.set(xlim=(-5,5),ylim=(0,.51),xlabel="Field reading",ylabel="Probability density")
a.legend(ncol=2,loc="upper center",frameon=False,fontsize=9)
curves=np.genfromtxt(ROOT/"narrow-curves.csv",delimiter=",",names=True)
z=curves[curves['a']==0]
b.axvspan(-HALF,HALF,color="#eee9d7")
for key,col,name in [('usual',blue,'Born rule'),('alternative',orange,'Alternative')]:
    b.plot(z['x'],z[key],color=col,lw=2.5,label=name)
b.set(xlim=(-4,4),ylim=(0,.58),xlabel="Field reading",ylabel="Probability density")
b.text(.63,.523,"32.56% inside",color=orange,weight="bold",fontsize=10)
b.text(.63,.465,"3.09% inside",color=blue,weight="bold",fontsize=10)
widths=np.linspace(.35,1.42,160)
ref=np.array([area(lambda z:g(z,0,w)**2,HALF) for w in widths])
alt=np.array([area(lambda z:(2*np.sqrt(2*w/(1+w*w))*g(z)-g(z,0,w))**2,HALF)
              if w<1 else q for w,q in zip(widths,ref)])
c.plot(widths,ref,lw=2.7,color=blue)
c.plot(widths,alt,lw=2.4,color=orange,ls=(0,(4,3)))
c.axvline(1.,lw=1.,ls="--",color=gray)
c.text(1.03,.86,"Agreement",color=green,weight="bold",fontsize=10)
c.text(1.03,.78,"from here",color=green,weight="bold",fontsize=10)
c.set(ylim=(0,.93),xlim=(.35,1.42),xticks=[.4,.6,.8,1.,1.2,1.4],
      xlabel="Width in vacuum RMS units",ylabel="Probability inside the central band")
c.yaxis.set_major_formatter(PercentFormatter(1,0))
for ax in [a,b,c]:
    ax.grid(axis="y",lw=.7,color="#d4e0e6")
    ax.set_axisbelow(True)
fig.text(.047,.075,"The shaded band runs from −0.5 to 0.5 in vacuum RMS units. These are calculations. The alternative fails a separate test of equivalent preparations.",fontsize=10.7,color=gray)
fig.savefig(ROOT/"narrow.png",dpi=160)
