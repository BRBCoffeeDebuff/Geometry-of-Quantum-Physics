"""Clock translation versus separate rotations of harmonics."""
from matplotlib import pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.9,4.95))
fig.subplots_adjust(left=.072,right=.969,top=.75,bottom=.19,wspace=.26)
fig.suptitle("Losing the time origin can leave interference intact",x=.035,y=.96,ha="left",weight="bold",fontsize=17)
x = [0,1,2]
a.bar(x,[3,1,0],color=blue,label="Bypass energy",width=.53)
a.bar(x,[0,2,3],bottom=[3,1,0],color=green,label="Signal energy",width=.53)
a.set(ylim=(0,3.8),yticks=[0,1,2,3],ylabel="Energy in fundamental units")
a.set_xticks(x,["Harmonic 3\nin bypass","Harmonics 1 + 2\nsplit between arms","Harmonic 3\nin signal"],fontsize=9)
a.legend(frameon=False,ncol=2,fontsize=9,loc='upper center')
a.set_title("A    Three ways to carry energy three",loc="left",weight="bold",pad=13)
rows = [v for v in read("bypass-twirl") if v["angles"]=="12"][:4]
for dx,k,c,l in [(-.175,'time',green,'One time shift'),(.175,'independent',orange,'Separate phases')]:
    b.bar(np.arange(4)+dx,[float(r[k])*100 for r in rows],color=c,width=.35,label=l)
b.set(ylim=(0,120),yticks=[0,25,50,75,100],ylabel="Failed match (%)")
b.set_xticks(range(4),["Neither","Second","Third","Both"],fontsize=10)
b.set_xlabel("Harmonics with a sign reversal")
b.legend(frameon=False,ncol=2,loc="upper center",fontsize=9)
b.set_title("B    Scramble before the readout",loc="left",weight="bold",pad=13)
fig.savefig(ROOT/"bypass.png",dpi=180)
