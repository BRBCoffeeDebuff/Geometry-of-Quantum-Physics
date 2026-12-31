import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,gray,green,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.2),layout="constrained")
rows=read("quietqubit-data")
a.bar([-.18,.82,1.82],[0,1,0],width=.36,color=blue,label="Sharp battery")
a.bar([.18,1.18,2.18],[.25,.5,.25],width=.36,color=orange,label="Coherent battery")
a.set(xticks=[0,1,2],ylim=(0,1.25),xlabel="Photons in the outgoing wave",ylabel="Probability",title="Two perfect transfers with mean one")
a.legend(loc="upper center",ncol=2,fontsize=9,frameon=False)
for v,c,label in [(1,orange,"Coherent"),(.4,green,"Partial"),(0,gray,"Dephased")]:
    q=[k for k in rows if float(k["visibility"])==v]
    b.plot([float(k["phase"])/np.pi for k in q],[float(k["Bell"]) for k in q],color=c,lw=2,label=label)
b.set(xlim=(0,2),xticks=[0,.5,1,1.5,2],ylim=(-.04,1.2),xlabel="Reader phase error in units of π",ylabel="Bell overlap",title="The same number histogram can hide phase loss")
b.legend(loc="upper center",ncol=3,fontsize=9,frameon=False)
fig.savefig(ROOT/"quietqubit.png",dpi=180)
