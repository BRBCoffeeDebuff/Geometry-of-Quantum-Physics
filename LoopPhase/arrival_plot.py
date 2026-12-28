"""The sharp separate-record cap, and one record attaining it."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,ink,blue,orange,gray,green
from arrival import optimum

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.8))
fig.subplots_adjust(left=.082,right=.963,bottom=.193,top=.737,wspace=.28)
fig.text(.027,.92,"How much could the recording surface know?",fontsize=17,weight="bold")
fig.text(.027,.842,"32 equally likely arrivals. Only a separate observer’s guess counts. Every launch enters the fringe test.",color=gray)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.20)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0,pad=6)
a.set_title("Best possible guess",weight="bold",loc="left",fontsize=12,pad=12)
x = np.linspace(0,np.sqrt(.1),280)**2
y = [100*optimum(32,t)[0] for t in x]
a.fill_between(100*x,100/32,y,color=green,alpha=.085)
a.plot(100*x,y,color=green,lw=2.6)
a.axhline(100/32,color=gray,ls="--",lw=1)
a.set_xlim(0,10)
a.set_ylim(0,64)
a.set_ylabel("Correct arrival guesses (%)")
a.set_xlabel("Mean neighboring error (%)",labelpad=9)
a.text(5,7,"Blind guess   3.125%",color=gray)
for z,v,t in [(1,19.9587,"1% error"),(6.698729,50,"Half correct")]:
    a.scatter([z],[v],s=40,color=orange,zorder=4)
    a.plot([z,z],[0,v],color=orange,ls=":",lw=1.2)
    a.text(z+.22 if z==1 else z-.35,v-3 if z==1 else v+2,t,color=orange,
           ha="left" if z==1 else "right",weight="bold")
b.set_title("One optimal record at 1% error",loc="left",fontsize=12,weight="bold",pad=12)
rows = [r for r in read("arrival-example") if r["n"]=="32"]
x = np.arange(-16,16)
y = np.array([float(rows[i]["both"]) for i in x])*100
b.bar(x,y,color=np.where(x==0,orange,blue),width=.82)
b.set_xlim(-16.6,15.7)
b.set_ylim(0,22)
b.set_xticks([-16,-12,-8,-4,0,4,8,12])
b.set_ylabel("Share of guesses (%)")
b.set_xlabel("Guessed bin minus actual bin, wrapped",labelpad=9)
b.text(1.25,19.3,"19.96% correct",color=orange,weight="bold")
b.text(-15.55,12.5,"Most mistakes\nare nearby",color=blue,linespacing=1.4)
fig.savefig(ROOT/"arrival.png",dpi=180)
