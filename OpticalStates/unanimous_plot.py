"""49V. Unanimity is informative because it also happens often."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray
from unanimous import H,HIGH,C,PRICE
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.1),layout="constrained")
a.barh([2,1,0],[H,21/32,HIGH],color=[gray,blue,orange],height=.55)
a.axvline(C,color="black",ls=":",lw=1.1)
a.set(yticks=[2,1,0],yticklabels=["One sign","Majority","Unanimous\nsubset"],xlim=(0,1.04),
      xlabel="Contrast within each reported set")
for j,v in enumerate([HIGH,21/32,H]):a.text(v-.03,j,f"{v:.3f}",ha="right",va="center",color="white",weight="bold")
a.set_title("A contrast alone can mislead",weight="bold",fontsize=12)
r=read("unanimous-parent")
x=np.array([float(i["rate"]) for i in r])
y=np.array([float(i["amplitude"]) for i in r])
b.plot(x,y,color=blue,lw=2,label="Earlier classical record")
b.plot(x,x*HIGH,color=orange,lw=2,label="Unanimous signs")
b.scatter([H,H],[H*HIGH,H-(2*H-1)*(1-C)],c=[orange,blue],zorder=4)
b.vlines(H,H-(2*H-1)*(1-C),H*HIGH,color="black",lw=1)
b.set(xlim=(.39,.81),ylim=(.37,.8),xlabel="Fraction with three matching signs",ylabel="Unconditional signed contrast")
b.set_title("The rate of agreement matters",weight="bold",fontsize=12)
b.legend(loc="upper left",frameon=False,fontsize=9)
fig.savefig(ROOT/"unanimous.png",dpi=180)
