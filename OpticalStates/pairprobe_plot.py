"""53C. Bounded interference response and the hidden shift."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,green,blue,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),layout="constrained")
r=read("pairprobe-frequencies")
r=[i for i in r if 0<=int(i["order"])<=13]
x=np.arange(len(r))
a.bar(x-.18,[float(i["value"]) for i in r],width=.36,color=blue,label="Continuous angle")
a.bar(x+.18,[float(i["grid"]) for i in r],width=.36,color=orange,label="Twelve angles")
a.set_xticks(x,[i["order"] for i in r])
a.set(xlabel="Difference of phase orders",ylabel="Four times dark rate",title="Bounded readout and a hidden alias",ylim=(-.02,2.58))
a.legend(frameon=False,ncol=2,loc="upper left",fontsize=9)
r=read("pairprobe-rotations")
for s,c,l in [("haar",orange,"Opposite pair, random mixer"),("fourier",blue,"Opposite pair, even split")]:
    q=[i for i in r if i["setting"]==s and i["wave"]=="opposite"]
    b.plot([int(i["m"]) for i in q],[float(i["score"]) for i in q],"o-",color=c,label=l)
b.axhline(1,color=green,label="Single mark, either sign")
b.set(xlabel="Number of paths",ylabel="Scaled dark rate",title="Three paths need a second orientation",ylim=(.83,2.35))
b.legend(loc="upper left",fontsize=9,frameon=False)
fig.savefig(ROOT/"pairprobe.png",dpi=180)
