"""46X. Harmonic measure and misses in the fixed optical comparison."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,ROOT,blue,orange,green,gray,style
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.75))
x=np.logspace(-12,-2)
for t,label,col in [(1,"Unlimited",gray),(.9936340144702,"Both signs",blue),
                    (.4968170072351,"Positive only",orange),(.0383957062168,"Away from zero",green)]:
    a.loglog(x,2*(x/2)**t,c=col,label=label,lw=2.3,ls=":" if t==1 else "-")
a.set(xlabel="RMS error on the measured interval",ylabel="Interior error bound",ylim=(1.e-12,6))
a.legend(frameon=False,fontsize=9,loc="lower right")
a.set_title("One sign costs precision during motion",loc="left",weight="bold",fontsize=11.8)
data=[r for r in read("windowclock-data") if r['n']=='4096']
y=[1000000*float(r['miss']) for r in data[:2]]
b.barh([1,0],y,color=[orange,blue],height=.33)
for i,t in enumerate(y):
    b.text(t+55,1-i,f"{t:,.0f}",va="center")
b.set_yticks([0,1],["Uniform","Near zero"])
b.axvline(400,ls="--",c=gray)
b.text(470,1.4,"Twice the calibration bias",color=gray,fontsize=10)
b.set(xlim=(0,3950),ylim=(-.53,1.66),xlabel="Predicted misses per million launches")
b.set_title("The same interval reveals different amounts",loc="left",weight="bold",fontsize=11.8)
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"windowclock.png",dpi=180)
