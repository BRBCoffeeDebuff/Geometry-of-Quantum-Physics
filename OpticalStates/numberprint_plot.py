import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,green,orange,gray,ROOT,read
style(plt)
data=read("numberprint-data")
q=data[-3:]
fig,(a,b)=plt.subplots(1,2,figsize=(11.65,4.45),layout="constrained")
for j,(key,l,c) in enumerate([("unchanged","Old reader",gray),("corrected","Best reader",blue),("energy_ceiling","Energy bound",green)]):
    a.bar(np.arange(3)+(j-1)*.26,[float(t[key]) for t in q],width=.26,label=l,color=c)
a.set(xticks=np.arange(3),xticklabels=["15 modes","3 modes","2 modes"],ylim=(0,1.08),ylabel="Joint success after counting",title="Same field counts, different damage")
a.legend(frameon=False,ncol=3,loc="upper center",fontsize=8.5)
for key,l,c in [("logical_ceiling","Logical ceiling",green),("corrected","Best joint recovery",blue)]:
    b.plot([2,3,5,8,13],[float(t[key]) for t in data[1:6]],"o-",color=c,label=l)
b.set(xlabel="Shared levels",ylabel="Probability",title="Unit receipt with a fluctuating field",ylim=(.25,1.08),xticks=[2,3,5,8,13])
b.legend(frameon=False,loc="center right",fontsize=9)
fig.savefig(ROOT/"numberprint.png",dpi=180)
