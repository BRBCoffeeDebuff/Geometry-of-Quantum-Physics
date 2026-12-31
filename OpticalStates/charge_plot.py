"""Compare scaled residual waves after one fixed debit."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,green,gray,blue,orange,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.6),gridspec_kw={"width_ratios":[1.,1]})
fig.subplots_adjust(top=.75,bottom=.19,left=.07,right=.975,wspace=.30)
fig.text(.04,.91,"Same detector rate, different outgoing light",fontsize=18,weight='bold',color=ink)
a.set_title("When the detector takes one unit",pad=15,weight='bold',color=ink,fontsize=12.5)
for i,(x,color,name) in enumerate([(1.10,blue,"Pay first"),(1.20,green,"Scale first")]):
    a.fill_between([x,x+.044],[.70,.70],alpha=.85,color=color)
    a.text(x+.022,.76,name,ha="center",color=color,weight="bold")
    a.text(x+.022,.33,"70%",ha="center",color="white",weight="bold")
a.set(ylim=(0,1.02),xlim=(1.075,1.27),xticks=[1.1,1.144,1.2,1.244],
      yticks=[0,.35,.70],xlabel="Final light frequency in detector units",ylabel="Probability in each interval")
a.text(1.172,.955,"The other 30% agree in both orders.",ha="center",fontsize=10,color=gray)
d=read("charge-curve")
v=lambda k:np.array([float(r[k]) for r in d])
b.step(v('width'),v('cap'),where="post",color=blue,lw=1.9,label="Best shape")
b.plot(v('width'),v('flat'),color=orange,lw=2.3,label="Flat wave")
b.scatter(v('width')[::34],v('path')[::34],s=16,color=orange)
b.axvline(1/11,ls=":",color=gray)
b.text(.101,.197,"First overlap",color=gray,fontsize=10)
b.set(xlim=(0,.60),ylim=(0,1.025),xlabel="Width of the incident frequency band",ylabel="Interference visibility")
b.legend(loc="lower right",frameon=False)
b.set_title("How much of the path can be hidden?",pad=15,weight='bold',color=ink,fontsize=12.5)
fig.savefig(ROOT/"charge.png",dpi=180)
