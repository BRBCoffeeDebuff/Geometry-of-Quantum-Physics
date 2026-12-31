"""50R. The comparison uses the very same input wave."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray
style(plt)
r=read("maskwave-turns")
def col(k):
    return np.array([float(v[k]) for v in r])
t=col("angle")
fig,(a,b)=plt.subplots(1,2,figsize=(9.4,4.15),layout="constrained",gridspec_kw=dict(width_ratios=[1.32,1]))
a.plot(t*180/np.pi,col("strong"),color=orange,lw=2,label="Unit transfer")
a.plot(t*180/np.pi,col("weak"),color=blue,lw=2,label="Qubit limit for equal gains")
a.plot(t*180/np.pi,col("one"),color=gray,ls=":",label="Single plus, both models")
a.set(xlabel="Input phase (degrees)",ylabel="Probability",xticks=[0,90,180,270,360],xlim=(0,360),ylim=(-.04,1.34))
a.legend(frameon=False,fontsize=8.7,loc="upper center")
a.set_title("Same singles, different agreement",fontsize=12,weight="bold")
b.fill_between([0,1],[1,1],color=orange,alpha=.15)
b.fill(np.r_[0,np.cos(t[:46]),0],np.r_[0,np.sin(t[:46]),0],color=blue,alpha=.23)
b.plot(np.cos(t[:46]),np.sin(t[:46]),c=blue)
b.scatter([1,2**-.5],[1,2**-.5],c=[orange,blue],s=47,zorder=4)
b.text(.15,.31,"One qubit\nchannel",color=blue,weight="bold")
b.text(.8,.92,"Extra",color=orange,ha="center")
b.set(xlim=(0,1.05),ylim=(0,1.05),xlabel="Cosine gain",ylabel="Sine gain")
b.set_aspect("equal")
b.set_title("Local rates allow the square",fontsize=12,weight="bold")
fig.savefig(ROOT/"maskwave.png",dpi=180)
