"""50N. Angular components of three different state assignments."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,orange,gray
style(plt)
r=read("phasecompletion-harmonics")
fig,a=plt.subplots(figsize=(8.7,4.1),layout="constrained")
for i,(key,label,c) in enumerate([("raw","Individual assignments",gray),("turned","Three-reader orbit",blue),("four","Four-reader control",orange)]):
    a.bar(np.arange(5)+(i-1)*.25,[float(v[key]) for v in r[:5]],.24,color=c,label=label)
a.set(xticks=range(5),xlabel="Cycles per turn of the input",ylabel="Matrix Fourier norm",ylim=(0,.425))
a.axvline(1.5,ls=":",lw=1,c=gray)
a.text(1.63,.20,"Higher harmonics are absent from\nthe three-reader orbit",fontsize=10,color=blue)
a.set_title("How much of a rotating state can stay hidden?",weight="bold",fontsize=12)
a.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"phasecompletion.png",dpi=180)
