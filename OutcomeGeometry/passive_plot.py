"""A zero made by interference and its price."""
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.7,4.9))
fig.subplots_adjust(left=.077,right=.966,top=.755,bottom=.19,wspace=.32)
fig.suptitle("How to build a test that stays dark on empty input",x=.025,y=.96,
             ha="left",weight="bold",fontsize=17)
rows = [r for r in read("passive-phase") if r["k"]=="2"]
for tag,c,label in [('first',blue,'One unit'),('blank',orange,'Empty'),('dephased',gray,'Empty, phase erased')]:
    a.plot([float(r["phase_pi"]) for r in rows],[100*float(r[tag]) for r in rows],
           color=c,lw=2.5,ls="--" if c==gray else "-",label=label)
a.legend(frameon=False,fontsize=9,loc="upper right")
a.set(xlabel="Reference phase (half-turns)",ylabel="All three tests pass (%)",xlim=(-.025,1.02),ylim=(-.15,5.2))
a.set_title("A    Set the phase for cancellation",loc="left",weight="bold",pad=13)
a.plot(0,0,"o",color=orange)
a.annotate("Cancellation",(0,0),(.12,.28),arrowprops=dict(arrowstyle="->"),fontsize=10)
for tag,c,label in [("1",blue,"One unit"),("0",orange,"Empty")]:
    rr = [r for r in read("passive-leak") if r["signal"]==tag]
    b.loglog([float(r['tau']) for r in rr],[float(r['raw']) for r in rr],color=c,
             marker="o",lw=2.2,label=label)
b.set(xlabel="Power fraction through each filter",ylabel="Joint probability per launch",xlim=(1.6,.000065))
b.legend(frameon=False,fontsize=9,loc="upper right")
b.set_title("B    Purify a noisy reference",loc="left",weight="bold",pad=13)
b.grid(axis='y',alpha=.18)
fig.savefig(ROOT/"passive.png",dpi=180)
