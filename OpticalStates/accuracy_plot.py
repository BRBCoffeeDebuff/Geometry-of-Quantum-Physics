"""40H. Error tolerance and starting stock."""
from common import read,style,ROOT,green,orange,gray,blue
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.65))
fig.subplots_adjust(top=.735,bottom=.224,left=.077,right=.966,wspace=.29)
fig.text(.036,.911,"The accuracy needed to see the cost of a weak push",weight="bold",fontsize=18.2)
fig.text(.036,.835,"A smaller push can look cheap. To keep the same limiting requirement on the controller, reduce the allowed error as the square of the push.",color=gray,fontsize=10.6)
rows=read("accuracy-curve")
R=[r for r in rows if float(r["t"])==.05]
def col(data,k):
    return np.array([float(r[k]) for r in data])
x=col(R,"lam")
a.fill_between(x,col(R,"lower"),col(R,"mean"),color=green,alpha=.29,label="Possible optimum at t = 0.05")
a.plot(x,col(R,"profile"),lw=2.4,color=blue,label="Limit as t falls to zero")
a.set(xscale="log",ylim=(0,.55),xlabel="Allowed error divided by t²",ylabel="Minimum mean initial stock  (quanta)")
a.legend(loc="upper right",frameon=False,fontsize=9.5)
a.set_title("A continuous range of costs",weight="bold",pad=12,fontsize=12)
D=sorted([r for r in read("accuracy-data") if r["law"]=="small"],key=lambda r:float(r["t"]))
for key,lab,co in [("mean","Constructed controller",green),("lower","Proved lower bound",orange)]:
    b.plot(col(D,"t"),col(D,key),"o-",ms=4.5,color=co,label=lab,lw=2)
b.axhline(float(D[0]["profile"]),color=blue,ls="--",lw=1.6,label="Limit   0.27639")
b.set(xscale="log",xlim=(.16,6e-6),ylim=(.26,.39),ylabel="Mean initial stock  (quanta)",xlabel="Mean number added by the push, t")
b.set_title("Fix the allowed error at t² / 16",weight="bold",pad=12,fontsize=12)
b.legend(loc="upper right",frameon=False,fontsize=9.5)
fig.text(.036,.05,"Stock counts what the controller has available before the experiment. These bounds assume conservation of total photon number.",color=gray,fontsize=10)
fig.savefig(ROOT/"accuracy.png",dpi=180)
