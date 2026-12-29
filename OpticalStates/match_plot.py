"""The price of asking for a match on every frequency at once."""
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.9,4.95))
fig.subplots_adjust(left=.082,right=.971,top=.751,bottom=.178,wspace=.28)
fig.suptitle("One binary match, with the probe chosen in advance",x=.035,y=.957,ha="left",weight="bold",fontsize=17)
rr = read("match-curve")
for tag,c,label in [('general',green,'Vacuum and one unit'),('coherent',blue,'Optimized coherent wave'),('distance',orange,'Wave optimized for distance')]:
    a.plot([float(r['B']) for r in rr],[100*float(r[tag]) for r in rr],c=c,label=label,lw=2.35)
    a.scatter(.5,100*float(rr[19][tag]),c=c,s=33)
a.set(xlim=(0,1.5),ylim=(0,106),ylabel="Flag on a fundamental reversal (%)",xlabel="Mean energy sent through device")
a.legend(frameon=False,fontsize=9,loc="lower right")
a.set_title("A    Test the lowest harmonic",loc="left",weight="bold",pad=12)
r = [row for row in read("match-cutoff") if row['kind']=="general"]
for tag,c,name in [('spent',green,'Through the device'),('bypass_if_one_per_mode',orange,'Through the bypass')]:
    b.loglog([int(v['K']) for v in r],[float(v[tag]) for v in r],marker="o",lw=2.2,color=c,label=name,ms=5)
b.set(xlabel="Highest harmonic in the finite circuit",ylabel="Mean energy in fundamental units",ylim=(.095,1.5e8))
b.legend(frameon=False,fontsize=9,loc="upper left")
b.set_title("B    Price one two-path implementation",loc="left",weight="bold",pad=12)
b.grid(axis="y",alpha=.17)
fig.savefig(ROOT/"match.png",dpi=180)
