"""Distance, composition and a testable three-mark constraint."""
from math import acos,cos,sin,sqrt
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,ink,blue,gray,green,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.26),gridspec_kw={"width_ratios":[.87,1.35]})
fig.subplots_adjust(left=.038,right=.967,top=.685,bottom=.203,wspace=.25)
fig.text(.034,.911,"Three marks expose a problem with a distance rule",fontsize=17,weight="bold")
fig.text(.034,.834,"Can one distance describe six recording patches and still let each act independently?",color=gray)
a.set_title("Three possible marks",loc="left",weight="bold",fontsize=12,pad=14)
a.set_aspect("equal")
a.axis("off")
a.set_xlim(-.2,1.28)
a.set_ylim(-.93,.93)
x=(sqrt(5)-1)/2
d=acos(sqrt(x))
z=np.linspace(-d,d,100)
a.plot(np.cos(z),np.sin(z),color=gray,lw=1.5,ls=":")
for j,t in enumerate((d,0,-d)):
    a.annotate("",xy=(cos(t),sin(t)),xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=blue,lw=2.4,mutation_scale=16))
    a.text(1.10*cos(t),1.10*sin(t),"ABC"[j],ha="center",va="center",weight="bold",fontsize=13)
a.text(.60,.22,"x",color=green,weight="bold",fontsize=14)
a.text(.60,-.29,"x",color=green,weight="bold",fontsize=14)
a.text(.46,-.91,"Squared overlaps     x,  x,  x⁶",ha="center",fontsize=11)
a.text(.46,.82,"x ≈ 0.618",ha="center",color=gray,fontsize=11)
b.set_title("When 90% of the neighboring contrast survives",loc="left",weight="bold",fontsize=12,pad=14)
r=next(r for r in read("distance-data") if r["adjacent"]=="0.9")
for j,(tag,name,col) in enumerate([("outer_if_product","Six independent patches",orange),
                                   ("minimum","Minimum for three marks",ink),
                                   ("outer_chord","Single squared chord rate",green)]):
    val=100*float(r[tag])
    b.barh(j,val,height=.28,color=col)
    b.text(0,j+.278,name,fontsize=11)
    b.text(val+1.5,j,f"{val:.2f}%",color=col,va="center",weight="bold",fontsize=11)
b.set_xlim(0,100)
b.set_ylim(-.4,2.76)
b.set_axisbelow(True)
b.grid(axis="x",alpha=.18)
b.set_yticks([])
b.set_xlabel("Contrast between A and C (%)",labelpad=7)
b.tick_params(length=0,pad=6)
b.spines["left"].set_visible(False)
fig.text(.034,.04,"The orange value is possible for six local interactions. Assigning it also to A and C would give a negative probability.",color=gray,fontsize=10)
fig.savefig(ROOT/"distance.png",dpi=180)
