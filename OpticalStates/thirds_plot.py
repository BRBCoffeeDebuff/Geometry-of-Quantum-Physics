import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,blue,orange,green,gray,read,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.1),layout="constrained")
x=np.linspace(.85,1.6,401)
a.plot(x,np.minimum(.4/x,.25*x),color=blue,lw=2,label="Rank ceiling")
a.axhline(.3,color=orange,ls="--",label="Weight needed")
a.axvspan(1.2,4/3,color=green,alpha=.12)
for r,t in [(1,"Equal"),(4/3,"4 to 3")]:
    a.plot(r,min(.4/r,.25*r),"o",color=green if r>1 else orange)
    a.annotate(t,(r,min(.4/r,.25*r)),xytext=(7,-13),textcoords="offset points")
a.set(xlabel="Ratio of occupied dimensions",ylabel="Conditional vacuum probability",ylim=(.19,.354),title="A narrow range works")
a.legend(frameon=False,ncol=2,fontsize=9,loc="upper center")
rows=read("thirds-levels")[:6]
v=np.array([float(r["vacuum"]) for r in rows])
p=np.array([float(r["photon"]) for r in rows])
b.bar(range(6),v,color=blue,label="Vacuum")
b.bar(range(6),p,bottom=v,color="#9fc9c1",label="One photon")
b.set(xlabel="Initial source level in thirds",ylabel="Joint probability",ylim=(0,.34),title="The six source levels")
b.legend(frameon=False,ncol=2,loc="upper center")
fig.savefig(ROOT/"thirds.png",dpi=180)
