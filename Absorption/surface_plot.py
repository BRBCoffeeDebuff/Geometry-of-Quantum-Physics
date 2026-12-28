"""Classical shadows shared by different oscillator number laws."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,ink,gray,blue,orange,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.85))
fig.subplots_adjust(top=.71,bottom=.17,left=.09,right=.97,wspace=.3)
x=np.linspace(-2.7,2.7,401)
def wave(v):
    return np.exp(-x**2/(2*v))/np.sqrt(2*np.pi*v)
a.plot(x,wave(.5),lw=4,c=blue,label="Step 1, vacuum")
a.plot(x,wave(.5),lw=1.8,ls="--",c=orange,label="Step ½, thermal")
a.plot(x,wave(.85),lw=2,c=green,label="Noisier port")
a.set(xlim=(-2.7,2.7),ylim=(0,.82),ylabel="Probability density",xlabel="Port quadrature")
a.legend(frameon=False,loc="upper right",fontsize=9)
a.set_title("Two scales give the same curve",pad=12,loc="left",fontsize=12)
n=np.arange(5)
b.bar(n-.17,n==0,width=.34,color=blue,label="Step 1")
b.bar(n+.17,2/3*(1/3)**n,width=.34,color=orange,label="Step ½")
b.legend(frameon=False)
b.set(xticks=n,xlabel="Occupation number",ylabel="Probability",ylim=(0,1.08))
b.set_title("Different inferred occupations",pad=12,loc="left",fontsize=12)
for ax in a,b:
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.16)
fig.text(.05,.92,"Both surfaces see the same fluctuations",size=17,weight="bold")
fig.text(.05,.835,"Left, the reconstructed input to the unused port. Right, what each quantum model assigns to it.",c=gray)
fig.savefig(ROOT/"surface.png",dpi=180)
