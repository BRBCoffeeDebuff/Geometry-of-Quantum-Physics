import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,green,orange
style(plt)
R=read("freeclick-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.25),layout="constrained")
q=[v for v in R if v["case"]=="integer"]
x=np.array([int(v["k"]) for v in q])
y=np.array([float(v["value"]) for v in q])/.8
a.plot(x,y,".-",c=blue,label="All higher responses free")
a.axhline(.5,ls="--",color=green,lw=1)
a.scatter([4],[.5],c=orange,zorder=4)
a.text(10,.541,"Four photons reach half",color=orange)
a.set(xlabel="Total photons at the final splitter",ylabel="Largest penalized score / efficiency",ylim=(-.02,.61),title="Only vacuum and one photon calibrated")
q=[v for v in R if v["case"]=="mismatch"]
x=[int(v["k"]) for v in q]
for key,c,label in [("bright",blue,"Bright port"),("dark",orange,"Dark port")]:
    b.plot(x,[float(v[key]) for v in q],"o-",c=c,label=label)
b.set(title="Different responses can fake transmission",xlabel="Total photons in the false signal",ylabel="Probability of a click",ylim=(-.045,1.08))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"freeclick.png",dpi=180)
