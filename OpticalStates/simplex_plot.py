"""38X. The physical metric in the plane of one net step."""
from math import sqrt
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,green,orange,gray,ink,ROOT

style(plt)
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(12.5,5.2),gridspec_kw={"width_ratios":[1,1,1.32]})
fig.subplots_adjust(top=.70,bottom=.245,left=.015,right=.977,wspace=.15)
fig.text(.04,.916,"When three receivers admit a fourth answer",fontsize=19,weight="bold")
fig.text(.04,.84,"The two drawings use the actual energy distance on the plane of one net step. Each blue point advances just one receiver.",color=gray)
for ax_,t,title in [(ax,0,"Equal cross terms"),(bx,1/6,"At the extra tie")]:
    a=.5-t
    b=.5+t
    x=sqrt((1-a)/2)
    y=sqrt(2*(1-b)-x*x)
    c=(x*x-y*y)/(2*y)
    r=c+y
    ax_.add_patch(plt.Circle((0,c),r,color=green,alpha=.09))
    ax_.add_patch(plt.Circle((0,c),r,ec=green,fill=False,lw=1.8))
    ax_.plot([-x,0,x,0,-x],[0,-y,0,y,0],color=gray,lw=1,ls="--")
    ax_.scatter([-x,0,x],[0,-y,0],color=blue,s=55,zorder=3)
    ax_.scatter([0],[y],color=orange,s=65,zorder=3)
    ax_.scatter([0],[c],marker="+",s=55,color=green)
    ax_.text(0,y+.1,"(1, 1, −1)",color=orange,ha="center",weight="bold")
    ax_.text(-x-.10,0,"1",ha="right",va="center",color=blue,weight="bold")
    ax_.text(x+.10,0,"2",ha="left",va="center",color=blue,weight="bold")
    ax_.text(0,-y-.17,"3",ha="center",color=blue,weight="bold")
    ax_.set(aspect="equal",xlim=(-.95,.95),ylim=(-1.12,1.12))
    ax_.axis("off")
    ax_.set_title(title,weight="bold",fontsize=12,color=ink,pad=12)
s=[v for v in read('simplex-energy') if float(v['t'])>=0]
for k,label,color in [('pair_gap','Worst pair',blue),('witness','Two forward, one back',orange)]:
    cx.plot([float(v['t']) for v in s],[float(v[k]) for v in s],lw=2,label=label,color=color)
cx.axhline(0,color=gray,lw=1,ls='--')
cx.scatter([1/6],[0],s=45,color=orange,zorder=3)
cx.set(xticks=[0,.05,.10,1/6,.2],xticklabels=['0','.05','.10','1/6','.20'],xlabel="Error in each cross term",ylabel="Extra energy required")
cx.set_title("Pair tests still pass",weight="bold",fontsize=12,color=ink,pad=12)
cx.legend(loc="lower left",bbox_to_anchor=(.005,.005),frameon=True,framealpha=1.,edgecolor="none",fontsize=9)
fig.text(.04,.047,"The green circle passes through all three intended marks. The fourth point joins it when two steps forward and one back cost the same energy.",color=gray,fontsize=10)
fig.savefig(ROOT/"simplex.png",dpi=180)
