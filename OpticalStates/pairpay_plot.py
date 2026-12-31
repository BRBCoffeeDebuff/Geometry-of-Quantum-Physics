"""Where a two-photon launch goes and what the loss allowance costs."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,gray,green,ROOT
style(plt)
a=read("pairpay-controls")
b=read("pairpay-power")
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,3.8),layout="constrained")
ind=[1,2,0,5]
labels=["One group","Three equal","Best passive","Joint control"]
base=np.zeros(4)
for name,color,key in [("Whole, correct",green,"success"),("Whole, wrong",orange,"wrong_pair"),("Split",gray,"split")]:
    width=np.array([100*float(a[i][key]) for i in ind])
    ax.barh(labels,width,left=base,color=color,label=name,height=.59)
    base+=width
ax.invert_yaxis()
ax.legend(loc="upper center",bbox_to_anchor=(.5,-.16),frameon=False,ncols=3,fontsize=8.5,columnspacing=.9,handlelength=1.)
ax.set(xlabel="All launches (%)",xlim=(0,100),title="Both photons must go to the answer")
eta=np.arange(.75,1.001,.001)
bx.plot(100*eta,100*.996*(.5+np.sqrt(6)/6)*eta**2*(1-1.e-5)**3,c=blue,label="Joint, with losses")
bx.axhline(100*19/32,color=orange,ls="--",label="Passive, ideal")
bx.axhline(100*float(b[0]["threshold"])/4000,color=gray,ls=":",label="4,000 launch cutoff")
bx.set(xlabel="Efficiency per photon (%)",ylabel="Whole and correct (%)",title="Counting every missed pair",xlim=(75,100),ylim=(45,94))
bx.legend(frameon=False,fontsize=9,loc="lower right")
fig.savefig(ROOT/"pairpay.png",dpi=180)
