"""50G. Rejection probability under specified alternatives."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,ROOT,read,blue,orange,gray
from scipy.stats import binom
style(plt)
r=read("triadtrial-data")
N=int(r[0]["launches"])
cut=int(r[0]["critical"])
x=np.arange(56)
fig,(a,b)=plt.subplots(1,2,figsize=(9.8,4.05),layout="constrained")
for i,c,label in [(0,orange,"Null boundary"),(1,blue,"Ideal")]:
    a.plot(x,binom.pmf(x,N,float(r[i]["rate"])),c=c,lw=2,label=label)
a.axvspan(-.5,cut+.5,color=blue,alpha=.08)
a.axvline(cut+.5,color=gray,ls=":",lw=1)
a.set(xlim=(-.5,55),ylim=(0,.145),xlabel="Scored trials out of 250,000",ylabel="Probability")
a.set_title("Reject at 22 or fewer",fontsize=12,weight="bold")
a.legend(frameon=False,fontsize=9)
p=float(r[1]["rate"])
x=np.linspace(0,130,301)
b.plot(x,binom.cdf(cut,N,p+(1-p)*x/1.e6),c=blue,lw=2)
b.axhline(.9,c=gray,ls=":")
b.scatter(1.e6*float(read("triadtrial-design")[0]["max_miss"]),.9,c=orange,zorder=4)
b.set(xlim=(0,130),ylim=(0,1.035),xlabel="Extra missing records per million launches",ylabel="Rejection probability")
b.set_title("Missed records erode power",fontsize=12,weight="bold")
fig.savefig(ROOT/"triadtrial.png",dpi=180)
