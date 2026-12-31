"""How clock resolution can stay finite for arbitrarily many independent readers."""
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
from common import ROOT,read,style,ink,blue,orange,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,5.18),gridspec_kw={"width_ratios":[.9,1.45]})
fig.subplots_adjust(left=.045,right=.963,top=.725,bottom=.18,wspace=.26)
fig.text(.03,.919,"Two blurred pairs leave six readable groups",fontsize=17,weight="bold")
fig.text(.03,.842,"Eight arrival slots. A quarter of neighboring contrast survives. Each observer sees a separate record.",color=gray)
a.set_title("What stays indistinguishable?",loc="left",weight="bold",fontsize=12,pad=13)
a.set_aspect("equal")
a.axis("off")
a.set_xlim(-1.24,1.24)
a.set_ylim(-1.24,1.24)
theta=np.pi/2-np.arange(8)*np.pi/4-np.pi/8
a.add_patch(Circle((0,0),1,facecolor="none",edgecolor="#aebfc5",lw=1.8,ls="--"))
for k in (0,2):
    t=np.linspace(theta[k],theta[k+1])
    a.plot(np.cos(t),np.sin(t),color=green,alpha=.22,lw=29,solid_capstyle="round")
for i,t in enumerate(theta):
    x,y=np.cos(t),np.sin(t)
    c=green if i<=3 else blue
    a.add_patch(Circle((x,y),.14,facecolor=c,edgecolor="white",lw=1))
    a.text(x,y,str(i),color="white",weight="bold",ha="center",va="center",fontsize=11)
a.text(0,.22,"Four single slots",color=blue,ha="center",weight="bold")
a.text(0,-.01,"Two pairs",color=green,ha="center",weight="bold")
a.text(0,-.29,"6 / 8 correct",ha="center",weight="bold",fontsize=13)
b.set_title("Accuracy as the number of observers grows",loc="left",weight="bold",fontsize=12,pad=13)
r=[r for r in read("many-data") if r["n"]=="8" and r["need"]=="0.25" and int(r["k"])<=1024]
k=[int(v["k"]) for v in r]
fix=[100*float(v["homogeneous"]) for v in r]
cap=[100*float(v["upper"]) for v in r]
b.plot(k,cap,color=gray,ls="--",lw=1.5)
b.plot(k,fix,color=blue,lw=2.2,marker="o",ms=4.5)
b.axhline(75,color=green,lw=2.4)
b.fill_between(k,np.maximum(75,fix),cap,color=gray,alpha=.1)
b.text(2,99,"Upper bound",color=gray,fontsize=10)
b.text(10,68,"Six groups, 75%",color=green,weight="bold")
b.text(2.2,32,"Equal blur at every slot",color=blue,weight="bold")
b.text(55,42,"Limit for equal blur   12.5%",color=gray,fontsize=10)
b.axhline(12.5,ls=":",lw=1.2,color=gray)
b.set_xscale("log",base=2)
b.set_xlim(1.9,1100)
b.set_xticks([2,4,8,16,32,64,128,256,512,1024],[2,4,8,16,32,64,128,256,512,1024])
b.set_ylim(8,106)
b.set_yticks([12.5,25,50,75,100],["12.5","25","50","75","100"])
b.grid(axis="y",alpha=.17)
b.tick_params(length=0,pad=6)
b.set_ylabel("Mean correct guesses (%)")
b.set_xlabel("Number of independent observers",labelpad=8)
b.spines["left"].set_visible(False)
fig.text(.03,.036,"The shaded interval contains the optimum. Either solid curve can be realized at the stated average contrast.",color=gray,fontsize=10)
fig.savefig(ROOT/"many.png",dpi=180)
