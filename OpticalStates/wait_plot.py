"""Response of a finite clock window and its failed controls."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.95),gridspec_kw={'width_ratios':[1.12,1]})
fig.subplots_adjust(left=.075,right=.95,top=.76,bottom=.18,wspace=.53)
fig.text(.035,.91,"What survives four independent waits?",fontsize=18,weight="bold",color=ink)
def values(rows,key):
    return np.array([float(r[key]) for r in rows])
data=read("wait-data")
x=values(data,"detuning")
for name,color,tag in [("uniform",gray,"uniform"),("triangular",blue,"triangular"),
                       ("optimal",green,"ideal line source")]:
    a.plot(x,abs(values(data,name)),lw=2,color=color,label=tag)
a.axvspan(0,.1,color=green,alpha=.08)
a.axvline(.1,color=green,lw=1,ls=':')
a.set(xlim=(0,.38),ylim=(0,.36),ylabel="Fraction of phase amplitude",xlabel="Distance from target frequency")
a.legend(loc="upper right",frameon=False,fontsize=10)
a.set_title("Unwanted frequencies",fontsize=13,weight="bold",pad=14,color=ink)
a.text(.01,.32,"Inside",fontsize=9,color=green)
a.text(.01,.298,"band",fontsize=9,color=green)
y=read("wait-controls")
cont=next(r for r in read("wait-continuous") if float(r['width'])==.001 and r['nodes']=='96')
z=[y[2],y[3],y[0],cont,y[1]]
for i,(r,color) in enumerate(zip(z,[orange,orange,green,blue,blue])):
    v=50*float(r["W"])
    b.barh(i,v,color=color,height=.54)
    b.text(v+.019,i,f"{v:.4f}",ha="left",va="center",fontsize=10,color=color)
b.set(yticks=np.arange(5),yticklabels=["Shared wait","Grid alias","Equal steps","Continuous bands","Unequal steps"],
      xlim=(0,.95),ylim=(4.65,-.65),xlabel="Excess over 50% (percentage points)")
b.set_title("What the tag reads",fontsize=13,weight="bold",pad=14,color=ink)
b.axvline(50/np.cosh(5)**2,ls=':',color=gray)
b.text(.038,4.48,"Dotted line = no-chain ceiling",color=gray,fontsize=9)
b.spines["left"].set_visible(False)
b.tick_params(axis='y',length=0,pad=6)
fig.savefig(ROOT/"wait.png",dpi=180)
