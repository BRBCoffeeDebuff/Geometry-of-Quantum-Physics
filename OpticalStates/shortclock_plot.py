"""52T. Diagnosing two ways to shorten the test."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,green,blue,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
r=read("shortclock-curve")
x=np.array([float(i["order"]) for i in r])
for name,color,label in [("fixed",gray,"Fixed turn"),("score",blue,"Random sampler"),("flip",orange,"With sign reversal")]:
    a.plot(x,[float(i[name]) for i in r],color=color,label=label,ls="--" if name=="fixed" else "-")
a.axhline(0,c=gray,lw=.7)
a.axvspan(2,2.1,color=green,alpha=.12)
a.set(xlabel="Total order above or at the target",ylabel="Normalized response",title="Short turns or strong rejection")
a.legend(frameon=False,ncol=3,loc="lower center",bbox_to_anchor=(.5,-.36),fontsize=9)
z=np.linspace(.01,np.pi,400)
b.plot(z,1-np.cos(z),color=gray,ls="--",label="Edge upper bound")
b.plot(z,1-1/np.cosh(z),color=blue,label="Random sampler")
b.plot(z,np.tanh(z/2)**2,color=orange,label="With sign reversal")
b.axvline(.2*np.pi,color=green,ls=":",label="One turn for ±0.1")
b.set(xlabel="Maximum angle × half-width",ylabel="Separation in normalized score",title="The price of a short clock")
b.legend(frameon=False,loc="upper left",fontsize=9)
fig.savefig(ROOT/"shortclock.png",dpi=180)
