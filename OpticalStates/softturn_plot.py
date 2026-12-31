"""45N. Same marginal, different conditional responses and recorded errors."""
from math import pi
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import expit,logit
from common import style,blue,green,orange,gray,ROOT
from softturn import intercept
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.55))
angle=np.linspace(.001,89.999,601)
x=np.sin(angle*pi/180)**2
for u in np.arange(.05,1.,.1):
    r=expit(4*logit(x)+intercept(u,4))
    a.plot(angle,r,c=blue,lw=1.2,alpha=.64)
a.plot(angle,x,c=orange,lw=3,label="Population mean")
a.legend(loc="upper left",frameon=False)
a.set(ylabel="Probability the left counter fires",ylim=(-.04,1.06))
a.set_title("Same average, sharper responses (K = 4)",loc="left",fontsize=12,weight="bold")
for k,c in [(1,gray),(2,blue),(4,green),(8,orange)]:
    b.plot(angle,2*x*(1-x)/k,c=c,lw=2.3,label=f"K = {k}")
b.legend(loc="upper left",frameon=False,fontsize=9)
b.set(ylabel="Smallest probability of neither or both",ylim=(-.018,.545))
b.set_title("Sharper responses permit fewer errors",loc="left",fontsize=12,weight="bold")
for ax in (a,b):
    ax.set(xlabel="Splitter rotation (degrees)",xticks=np.arange(0,91,15),xlim=(0,90))
    ax.grid(alpha=.15)
fig.tight_layout(pad=1.25,w_pad=2)
fig.savefig(ROOT/"softturn.png",dpi=180)
