import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
import numpy as np
style(plt)
q=read("equalsteps-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.45),layout="constrained")
for lab,c,title in [("large",blue,"Largest share reports"),("small",orange,"Smallest share reports")]:
    t=[r for r in q if r["case"]==lab]
    a.plot([float(r["x"]) for r in t],[float(r["cost"]) for r in t],"o-",color=c,label=title)
a.axhline(.5,color=gray,ls=":")
a.set(xlabel="Action fraction at the reporting lamp",ylabel="Mean absolute phase order",title="Minimum price with two equal dark inputs")
a.legend(frameon=False,fontsize=9)
t=np.linspace(0,1,300)
p=np.cos(np.pi*t/2)**2
b.plot(t,(1-p)**2,color=green,label="Narrow yes space")
b.plot(t,1-p*p,color=orange,label="Wide yes space")
b.plot(t,p,color=blue,ls="--",label="Same real overlap")
b.set(xlabel="Action fraction used in a separate test",ylabel="Probability or overlap",title="Two readers at the same minimum",ylim=(-.04,1.05))
b.legend(frameon=False,fontsize=8.2,loc="upper center",bbox_to_anchor=(.5,-.145),ncol=3,columnspacing=.8,handlelength=1.5)
fig.savefig(ROOT/"equalsteps.png",dpi=180)
