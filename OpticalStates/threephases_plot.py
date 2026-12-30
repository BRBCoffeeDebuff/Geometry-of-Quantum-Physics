import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
q=read("threephases-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.4),layout="constrained")
for case,c,l in [("smooth",blue,"Commuting controls"),("noncommuting",orange,"Mixed bases")]:
    t=[d for d in q if d["case"]==case and float(d["flag_error"])>1e-13]
    a.plot([float(d["word_error"]) for d in t],[float(d["flag_error"]) for d in t],color=c,lw=2,label=l)
p=np.geomspace(1e-10,1.,200)
a.plot(p,np.minimum(1.,np.sqrt(408*p)/9),":",color=gray,lw=2,label="Guaranteed ceiling")
a.set(title="Different tests on the same phase controls",xscale="log",yscale="log",xlabel="Error in the late phase pattern",ylabel="Probability of other than one flag")
a.legend(frameon=False,fontsize=9,loc="lower right")
names=["ideal","extra","negative"]
for i,(name,c,l) in enumerate(zip(names,[green,blue,orange],["Calibrated","Extra common turn","Signed response"])):
    t=next(r for r in q if r["case"]==name)
    b.bar(np.arange(4)+.21*(i-1),[float(t[s]) for s in ("zero","one","two","three")],.21,color=c,label=l)
b.set(title="All three read every pattern correctly",xticks=np.arange(4),xlabel="Number of flags",ylabel="Probability",ylim=(0,1.09))
b.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"threephases.png",dpi=180)
