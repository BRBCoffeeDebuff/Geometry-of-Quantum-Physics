"""29C. Alarm alone leaves an interval for the error of a sequential measurement."""
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from coherent import bounds
from common import ROOT,style,ink,blue,orange,green,gray
style(plt)
fig=plt.figure(figsize=(13,6.4))
fig.text(.064,.900,"What a single alarm rate can hide",fontsize=20,weight="bold")
fig.text(.064,.818,"The horizontal axis uses coherent inputs. The vertical axis checks the same meter after a clock-level measurement.",color=gray,fontsize=11.8)
gs=fig.add_gridspec(1,2,left=.087,right=.962,bottom=.24,top=.675,wspace=.36)
x=np.linspace(0.,1.,1501)
for i,d in enumerate((3,2)):
    ax=fig.add_subplot(gs[i])
    for outside in (True,False):
        lo,hi=np.array([bounds(d,outside,z) for z in x]).T
        col=blue if not outside else orange
        ax.fill_betweenx(x,(1-hi)/2,(1-lo)/2,color="#facbb1" if outside else "#bdd7ec")
        for val in (lo,hi):
            ax.plot((1-val)/2,x,color=col,lw=1.7)
    ax.plot(x/2,x,ls="--",lw=1.75,color=green)
    ax.set_xlim(0,.715 if i==0 else .62)
    ax.set_ylim(0,1.01)
    ax.set_xlabel("Alarm probability",labelpad=7)
    ax.set_ylabel("Sequential wrong-label rate")
    ax.xaxis.set_major_formatter(PercentFormatter(1,0))
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.set_title(("Three input levels","Two input levels")[i],loc="left",pad=14,fontsize=13,weight="bold")
    if not i:
        ax.plot([.25,.25],[1/3,.75],color=ink,marker="o",lw=2.8)
        ax.text(.235,.798,"75%",color=ink,weight="bold",ha="right")
        ax.text(.253,.180,"33⅓%",color=ink,weight="bold")
        ax.text(.401,.075,"At 25% alarms\nwith three labels",color=ink,weight="bold")
    else:
        ax.text(.375,.18,"Extra label\nallowed",color=orange,weight="bold")
        ax.annotate("",xy=(.323,.499),xytext=(.4,.305),arrowprops=dict(arrowstyle="->",color=orange))
        ax.text(.037,.853,"Two labels only",color=green,weight="bold")
        ax.annotate("",xy=(.365,.73),xytext=(.23,.825),arrowprops=dict(arrowstyle="->",color=green))
for x0,mark,col,title in ((.08,"■",blue,"Labels within the input set"),(.396,"■",orange,"Further possibilities with an extra label"),(.773,"┄",green,"Phase randomized")):
    fig.text(x0,.065,mark,color=col,fontsize=15)
    fig.text(x0+.022,.067,title,color=gray,fontsize=11)
fig.savefig(ROOT/"coherent.png",dpi=165,facecolor="white")
