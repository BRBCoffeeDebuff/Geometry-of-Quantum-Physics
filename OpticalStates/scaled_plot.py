"""Two orders of the same operations and a visibility check."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ink,green,gray,blue,orange,ROOT

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.55),gridspec_kw={"width_ratios":[1.04,1]})
fig.subplots_adjust(top=.76,bottom=.19,left=.04,right=.96,wspace=.32)
fig.text(.04,.91,"Make the traveling wave agree in both arms",fontsize=17,weight="bold",color=ink)
a.set(xlim=(-.1,10.1),ylim=(-.25,3.25))
a.axis('off')
a.set_title("Same wave phase, different running times",pad=14,fontsize=12.5,color=ink,weight='bold')
for j,(first,last,color) in enumerate([("Scale × 1.1","Wait 10π",blue),("Wait 11π","Scale × 1.1",green)]):
    y=2.55-1.22*j
    a.plot([.2,1,9,9.8],[1.94,y,y,1.94],color=color,lw=2)
    for x,word in [(2.75,first),(7.25,last)]:
        a.text(x,y,word,ha='center',va='center',weight='bold',color=color,
               bbox=dict(boxstyle='round,pad=.55',facecolor='white',edgecolor=color,lw=1.5))
    a.annotate("",(5.4,y),(4.75,y),arrowprops=dict(arrowstyle='-|>',color=color,lw=2))
a.text(5,.44,"An internal clock must experience",ha='center',color=gray)
a.text(5,.10,"the extra half turn in the lower arm.",ha='center',color=gray)
data=read("scaled-curve")
for key,col,label,ls in [("common",green,"Same clock time","-"),("loss",orange,"Fixed path leak","--"),("visibility",blue,"Clock time differs","-")]:
    b.plot([float(r["tau"]) for r in data],[float(r[key]) for r in data],lw=2.4,color=col,label=label,ls=ls)
b.set(xlim=(0,2*np.pi),ylim=(0,1.08),xticks=[0,np.pi,2*np.pi],xticklabels=["0","π","2π"],
      xlabel="Programmed duration difference",ylabel="Visibility")
b.legend(frameon=False,ncol=1,fontsize=9,loc="lower center")
b.set_title("A false match at half a turn",weight="bold",fontsize=12.5,pad=14,color=ink)
fig.savefig(ROOT/"scaled.png",dpi=180)
