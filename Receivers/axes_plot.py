"""32E. Where the distance on the unit ball becomes a cost in energy."""
from common import ROOT,read,style,orange,green,blue,gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,6.25))
fig.subplots_adjust(top=.74,bottom=.236,left=.084,right=.963,wspace=.34)
fig.text(.035,.92,"How much energy must cross between the same two pads?",size=15.8,weight="bold")
fig.text(.035,.844,"Three perpendicular measurements, chosen after the wave is prepared. Each setting is equally likely. No energy escapes the pair.",color=gray)
x=np.arange(3)
a.bar(x,100*np.array([1,1/np.sqrt(2),1/np.sqrt(3)])/2+50,width=.55,color=green)
a.bar(x,50*(1-1/np.sqrt([1,2,3])),bottom=50*(1+1/np.sqrt([1,2,3])),width=.55,color=orange)
for k in x:
    y=50*(1+1/np.sqrt(k+1))
    a.text(k,y-10,f"{y:.2f}%",ha="center",color="white",weight="bold")
    if k: a.text(k,(y+100)/2-2.1,f"{100-y:.2f}%",ha="center",color="white",weight="bold")
a.set(ylim=(0,105),xticks=x,xticklabels=["One axis","Two axes","Three axes"],ylabel="Share of a unit pulse (%)")
a.set_title("All the energy ends on one pad",loc="left",weight="bold",pad=14,size=12)
from matplotlib.patches import Patch
a.legend(handles=[Patch(color=green,label="Local wave"),Patch(color=orange,label="Transfer")],
         frameon=False,ncol=2,fontsize=10,loc="lower center",bbox_to_anchor=(.5,-.265))
r=read("axes-curve")
p,c,d=[np.array([float(v[k]) for v in r]) for k in ("q","sharp","coarse")]
b.plot(p*100,c,color=blue,lw=2.5,label="Full record")
b.plot(p*100,d,color=gray,lw=2,ls="--",label="Mean alone")
b.vlines(200/3,d[200],c[200],color=orange,lw=2)
b.scatter([200/3,200/3],[d[200],c[200]],color=orange,zorder=5)
b.annotate("Two-photon example",xy=(200/3,c[200]),xytext=(12,.308),color=orange,
           arrowprops=dict(arrowstyle="->",color=orange),fontsize=10)
b.text(69,.172,".195",color=blue,fontsize=10)
b.text(69,.068,".089",color=gray,fontsize=10)
b.set(xlim=(0,100),ylim=(-.012,.456),xlabel="Trials with one pad holding both units (%)",ylabel="Minimum transfer (energy units)")
b.set_title("With two units, the mean can mislead",loc="left",pad=14,weight="bold",size=12)
b.legend(frameon=False,ncol=2,fontsize=10,loc="lower center",bbox_to_anchor=(.5,-.265))
fig.text(.035,.04,"The right panel assumes exactly two units, either together or evenly split. The calculation permits an arbitrary choice of which pad wins.",size=10,color=gray)
fig.savefig(ROOT/"axes.png",dpi=180)
