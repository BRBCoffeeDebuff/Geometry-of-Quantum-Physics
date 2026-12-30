"""48T. A coherent measurement reveals a quartic difference."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.65),layout="constrained")
D=read("shortmix-angle")
a.plot([np.degrees(float(q['phase'])) for q in D],[100*float(q['one_gap']) for q in D],lw=2.5,color=blue)
a.set(xticks=np.arange(0,181,30),xlabel="Phase between the two times (degrees)",ylabel="Single-count difference (percentage points)")
a.set_title("Mixing the two middle times",weight='bold',pad=12)
a.axvline(60,ls="--",color=green)
t=read("shortmix-data")[3:]
for i,(k,label,c) in enumerate([("one_gap","One count",blue),("TV","Odd count",green)]):
    b.bar(np.arange(3)+(i-.5)*.34,[100*float(q[k]) for q in t],width=.34,color=c,label=label)
b.axhline(.20,lw=1.7,ls='--',color=orange,label="Combined error allowance")
b.set(xticks=range(3),xticklabels=['Best pair','Four equal','Half sine'],ylabel="Rate difference (percentage points)")
b.set_title('Which wave should the counter see?',weight='bold',pad=12)
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"shortmix.png",dpi=180)
