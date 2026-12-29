"""Where a source with the right low moments fails."""
from common import ROOT,style,read,blue,orange,gray
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.35))
fig.subplots_adjust(left=.074,right=.969,top=.70,bottom=.20,wspace=.285)
fig.text(.04,.91,"Three checks agree, yet the energy histograms differ",size=16.2,weight="bold")
fig.text(.04,.816,"The sources have the same mean, variance and zero-energy probability. Smoothing reveals the failed premise.",color=gray)
r=read("spectrum-data")
col=lambda k:np.array([float(v[k]) for v in r])
x=np.arange(len(r))
a.bar(x-.185,col("exact"),width=.37,color=blue,label="Ceiling law")
a.bar(x+.185,col("other"),width=.37,color=orange,label="Three levels")
a.set_xticks(x,labels=["0",".25",".5","1","1.5","2","3","4","5","7","10","∞"])
a.legend(frameon=False,loc="upper right",fontsize=10)
a.set(xlabel="Right edge of energy bin  (zero shown separately)",ylabel="Probability in bin",ylim=(0,.605))
a.set_title("One pulse, two energy laws",size=12,pad=11)
r=[t for t in read("spectrum-control") if float(t["u"])<=2]
x=col("u")
b.plot(x,col("speed2")/col("cap2"),color=orange,lw=2,marker="o",ms=4)
b.axhline(1,color=blue,lw=2)
b.fill_between(x,1,2.2,color=orange,alpha=.055)
b.set(xlabel="Smoothing depth in time units",ylabel="Squared speed divided by allowed value",xlim=(-.02,2.02),ylim=(.5,2.2))
b.text(.05,1.98,"Above the speed limit",color=orange,size=10)
b.set_title("The boundary alone misses a violation",size=12,pad=11)
fig.savefig(ROOT/"spectrum.png",dpi=180)
