import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.4),layout="constrained")
q=read("turnprogram-data")
x=np.array([float(z["score"]) for z in q])
for col,c,l in [("distance",blue,"Actual distance in example"),("lower",orange,"Guaranteed with trusted inputs")]:
    a.plot(x,[float(z[col]) for z in q],color=c,lw=2.4,label=l)
a.scatter([1],[.5],color=green,s=50,label="Label sent instead",zorder=4)
a.set(title="Can the receiver tell which turn occurred?",xlabel="Agreement with the four ideal readers",ylabel="Trace distance of history mixtures",xlim=(.87,1.006),ylim=(-.02,1.07))
a.legend(frameon=False,fontsize=9,loc="center left")
a.get_legend().set_bbox_to_anchor((0,.34))
m=read("turnprogram-labels")
for i,label in enumerate(["No turn","Turn"]):
    b.bar(np.arange(6)+.34*(i-.5),[float(m[i]["symbol_"+str(j)]) for j in range(6)],width=.33,label=label,color=(blue,orange)[i])
b.set(xticks=range(6),xticklabels=["Y+","Y−","X+","X−","X+′","X−′"],ylim=(0,.32),title="A source label changes the conclusion",ylabel="Chance of receiving each symbol",xlabel="Two symbols shared and four private")
b.legend(frameon=False,ncol=2,loc="upper center")
fig.savefig(ROOT/"turnprogram.png",dpi=180)
