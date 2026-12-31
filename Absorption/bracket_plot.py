"""Exact scale ranges versus finite witness means."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,blue,green,orange,gray,ink
from bracket import expect

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,4.95),gridspec_kw={"width_ratios":[1,1.15]})
fig.subplots_adjust(top=.72,bottom=.19,left=.083,right=.965,wspace=.32)
p=np.linspace(0,1,250)
a.plot(p,expect(p/2),c=blue,lw=2.5,label="One arm")
a.plot(p,expect(p),c=orange,lw=2.5,label="Paired readings")
a.axhline(0,ls="--",color=gray)
a.scatter([.95,.95],[expect(.475),expect(.95)],color=[blue,orange],s=55,zorder=5,ec="white")
a.legend(frameon=False,loc="lower left",fontsize=10)
a.set(xlim=(0,1),ylim=(-.22,.9),xlabel="One-photon fraction at the input",ylabel="Mean of the lower-scale test")
a.set_title("A negative score excludes small steps",pad=12,loc="left",fontsize=11.5)
for y,l,r,text,c in [(2,0,1,"Either arm alone",blue),(1,.90,1,"Joint, exact law",orange),(0,.70,1.25,"Joint, finite test",green)]:
    b.plot([l,r],[y,y],c=c,lw=6,solid_capstyle="butt")
    b.scatter([l,r],[y,y],ec=c,fc=["white" if l==0 or y==0 else c,"white" if y==0 else c],zorder=4,s=55)
    b.text(.015,y+.18,text,color=c,weight="bold",fontsize=10)
b.set(xlim=(-.05,1.33),ylim=(-.43,2.65),yticks=[],xlabel="Action step in calibrated units",
      xticks=[0,.25,.5,.7,.9,1,1.25],xticklabels=["0",".25",".5",".7",".9","1","1.25"])
b.spines["left"].set_visible(False)
b.grid(axis="x",alpha=.13)
b.set_title("Which steps survive at 95%?",pad=12,loc="left",fontsize=11.5)
fig.text(.05,.92,"The paired record can exclude a small action step",size=16,weight="bold")
fig.text(.05,.84,"Equal split. Dots mark the proposed source. The finite interval assumes both planned tests pass.",c=gray)
fig.savefig(ROOT/"bracket.png",dpi=180)
