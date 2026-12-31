"""42Z. Operator cutoff and identical variances."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,orange,gray,green

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(12,4.9))
fig.subplots_adjust(left=.072,right=.981,bottom=.18,top=.755,wspace=.295)
fig.text(.043,.905,"One local current has Gaussian fluctuations under a short-distance bound",fontsize=15.7,color=ink,weight="bold")
r=[d for d in read("shortcomm-data") if d["test"]=="three"]
for k,col,label in (("real",blue,"One edge"),("wrong_projection",orange,"Two edges")):
    ax.semilogx([int(d["m"]) for d in r],[float(d[k]) for d in r],base=2,lw=2,marker="o",color=col,label=label,ms=5)
ax.axhline(float(r[-1]["gaussian"]),color=gray,lw=1.5,ls="--",label="One-current prediction")
ax.set_ylim(.05,.58)
ax.set_xticks([2,4,8,16,32,64],["2","4","8","16","32","64"])
ax.set_xlabel("Filled levels below the cut")
ax.set_ylabel("Mean cosine")
ax.set_title("Which levels can exchange particles?",fontsize=11.5,pad=11)
ax.legend(loc="lower center",ncol=2,frameon=False,fontsize=9)
x=np.linspace(-3.7,3.7,501)
def normal(v):
    return np.exp(-.5*x*x/v)/np.sqrt(2*np.pi*v)
ay.plot(x,normal(1),color=blue,lw=2.5,label="One vacuum")
ay.plot(x,.5*(normal(.19)+normal(1.81)),color=orange,lw=2.5,label="Two strengths")
ay.set_title("Equal variances after 90% transmission",fontsize=11.5,pad=11)
ay.set_xlabel("Reading in vacuum units")
ay.set_ylabel("Probability density")
ay.legend(loc="upper right",frameon=False,fontsize=9)
fig.savefig(ROOT/"shortcomm.png",dpi=180)
