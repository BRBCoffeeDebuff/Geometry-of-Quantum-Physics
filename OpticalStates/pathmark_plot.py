"""52Z. Competing path codes and charge diagnostics."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,green,blue,orange,gray,style
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
r=read("pathmark-data")
u=np.arange(len(r))
for j,(k,c,l) in enumerate([("code_cost",gray,"Fails unknown phases"),("haar",blue,"Mean, opposite pair"),("tensor_cost",orange,"Worst, opposite pair")]):
    a.bar(u+(j-1)*.23,[float(i[k]) for i in r],width=.22,label=l,color=c)
a.axhline(1,color=green,lw=2,label="Single mark")
a.set_xticks(u,[i["m"] for i in r])
a.set(xlabel="Paths",ylabel="Surface cost",title="What it costs to identify a path",ylim=(0,2.45))
a.legend(frameon=False,ncol=2,fontsize=8.5,loc="upper center")
v=np.linspace(0,1,301)
b.plot(v,100*v,color=blue,label="Reference bright")
b.axhline(100/3,color=green,label="First exit after even three-way split")
b.axhline(100,color=orange,ls="--",label="Right label with no mixing")
b.set(xlabel="Forward weight",ylabel="Probability (%)",title="Path readings miss the sign",ylim=(-3,107))
b.legend(frameon=True,framealpha=.97,loc="lower right",fontsize=9)
fig.savefig(ROOT/"pathmark.png",dpi=180)
