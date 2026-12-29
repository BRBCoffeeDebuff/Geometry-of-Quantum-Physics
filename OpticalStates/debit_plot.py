"""38U. Two observables for the same direct light-rotor exchange."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ink,ROOT

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.6,4.85),gridspec_kw={"width_ratios":[1.1,1]})
fig.subplots_adjust(top=.72,bottom=.22,wspace=.31,left=.075,right=.98)
fig.text(.04,.915,"Where did one unit go?",fontsize=19,weight="bold")
fig.text(.04,.847,"The light can lose exactly one excitation while the ring gains a step. The surviving wave can still change.",color=gray)
r=[v for v in read('debit-data') if v['series']=='primary']
x=np.arange(len(r))
for j,(f,name,color) in enumerate([('flat','Fixed phase',blue),('exchanged','Changing phase',green)]):
    ax.bar(x+.195*(2*j-1),[float(v[f]) for v in r],width=.37,label=name,color=color)
ax.set(xticks=x,xticklabels=[v['n'] for v in r],xlabel="Initial light excitations",ylim=(0,1.055),
       ylabel="Chance of exactly one exchange")
ax.legend(ncol=2,loc="lower left",bbox_to_anchor=(-.01,1),frameon=False,fontsize=10)
ax.annotate("Miss",xy=(7,.018),xytext=(7,.29),color=orange,ha="center",
            arrowprops=dict(arrowstyle="->",color=orange))
p=read('debit-phase')
for lab,color,code,m in [("1 & 3",green,"joint13","o"),("3 & 9",blue,"joint39","s")]:
    s=[v for v in p if v['method']=='pair']
    bx.plot(np.arange(6),[float(v[code]) for v in s[:6]],color=color,label=lab)
    dots=[v for v in p if v['method']=='rotor']
    bx.scatter([0,1],[float(v[code]) for v in dots],s=40,marker=m,color=color,zorder=5)
bx.axhline(.5,color=orange,lw=1.5,ls="--")
bx.text(.12,.515,"Coherent lowering with no phase change",color=orange,fontsize=10)
bx.text(2.5,.708,"Both approach 75%",color=ink,fontsize=10)
bx.set(xticks=np.arange(6),xticklabels=[v['K'] for v in s[:6]],xlabel="Designed range K",ylabel="Joint interference probability",ylim=(.475,.79),yticks=[.5,.6,.7,.75])
bx.legend(title=None,frameon=False,ncol=2,loc="lower left",bbox_to_anchor=(0,1),fontsize=10)
fig.text(.04,.047,"Left   Nine equal pushes, matched duration.     Right   Each pair is a superposition. Lines use two states. Dots include the rotor ladder.",fontsize=10,color=gray)
fig.savefig(ROOT/"debit.png",dpi=180)
