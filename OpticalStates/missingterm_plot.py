"""48U. Removing a single exchange ambiguity."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,blue,orange,green
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.6),layout="constrained")
r=read("missingterm-break")
for key,label,j,c in [('A','Source C',0,blue),('B','Source D',1,green)]:
    a.bar(np.arange(5)+.17*(2*j-1),[100*float(t[key]) for t in r if t['measure']=='input'],
          width=.34,color=c,label=label)
a.set(xticks=range(5),xlabel="Incoming photons",ylabel="Launches (%)",ylim=(0,46))
a.legend(frameon=False,loc="upper left",fontsize=9)
a.set_title("Same clock and same smooth-mode counts",weight='bold',pad=12,fontsize=13)
r=read("missingterm-opt")
b.plot([float(t['ratio']) for t in r[:-1]],[1e6*float(t['gap']) for t in r[:-1]],lw=2.4,color=blue)
b.plot(float(r[-1]['ratio']),1e6*float(r[-1]['gap']),'o',color=orange)
b.annotate("Strongest response",xy=(.423,225),xytext=(.7,199),
           arrowprops=dict(arrowstyle="->",color=orange),color=orange,fontsize=10)
b.set(xlabel="First / middle amplitude, last cancelled",ylabel="A/B gap per million launches",ylim=(0,252))
b.set_title("Four-count test on the original sources",weight='bold',pad=12,fontsize=13)
fig.savefig(ROOT/"missingterm.png",dpi=180)
