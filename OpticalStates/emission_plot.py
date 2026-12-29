"""Separate emission frequency from photons per launch at the same field response."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.85,5.25))
fig.subplots_adjust(left=.09,right=.96,top=.745,bottom=.21,wspace=.32)
fig.suptitle("The same average waveform can hide rare, bright bursts",x=.029,y=.962,ha="left",weight="bold",fontsize=17)
rows = [r for r in read("emission-modes") if r["kind"]=="ripple" and r["b"]=="0.4"][:7]
a.bar(np.arange(1,8),[100*float(r['output']) for r in rows],color=blue,width=.7)
a.set_title("A    Ideal clock change on empty input",loc="left",weight="bold",pad=13)
a.set(xlabel="Output harmonic",ylabel="Mean photons per 100 launches",ylim=(0,6))
a.text(.95,.86,"7.21 photons per 100 launches\n3.46 launches with any light",transform=a.transAxes,ha="right",va="top",color=blue,fontsize=11)
s = [r for r in read("emission-rare") if r["active_modes"]=="64"]
x = [100*float(r['click']) for r in s]
y = [float(r['number']) for r in s]
b.set_xscale('log')
b.set_yscale('log')
b.plot(x,y,"o-",c=orange,lw=2,ms=6)
u = read("emission-data")[2]
b.scatter([100*float(u["click"])],[float(u["number"])],c=green,s=65)
b.text(2.4,.067,"Ideal",ha="right",color=green,fontsize=11)
b.text(.22,615,"Rare high gain",color=orange,fontsize=11)
b.text(.13,226,"0.10% lit, mean 165.5",color=orange,fontsize=10)
b.set_title("B    Fewer lit launches can cost more",loc="left",weight="bold",pad=13)
b.set(xlabel="Launches with light (%)",ylabel="Mean photons per launch",ylim=(.03,4700),xlim=(.006,27))
b.set_xticks([.01,.1,1,10],[".01",".1","1","10"])
b.grid(True,which="major",alpha=.15)
fig.text(.034,.043,"Clock ripple of 0.4 radians. The second device uses a random choice among 64 modes. Both panels show calculations.",fontsize=10,color=gray)
fig.savefig(ROOT/"emission.png",dpi=180)
