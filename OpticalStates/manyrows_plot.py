"""42H. Two different photon-number laws and the records that distinguish them."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,read,ink,blue,orange,green,ROOT

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.9,4.85))
fig.subplots_adjust(left=.08,right=.97,bottom=.18,top=.75,wspace=.3)
fig.text(.035,.91,"One lamp sends triples and the other never does",
         fontsize=16.4,color=ink,weight="bold")
p=np.arange(4)
for shift,c,lbl in [(-.17,blue,"Even"),(.17,orange,"Odd")]:
    r=next(v for v in read("manyrows-occupancy") if v["receiver"]=="direct" and v["source"]==lbl.lower())
    ax.bar(p+shift,[100*float(r["p"+str(i)]) for i in p],width=.32,label=lbl,color=c)
ax.set_xticks(p)
ax.set_ylim(0,97)
ax.legend(ncol=2,loc="upper center",frameon=False,fontsize=9)
ax.set_ylabel("Share of launches (%)")
ax.set_xlabel("Photons sent")
ax.set_title("Same mean, same number of pairs on average",pad=14,fontsize=11)
r=read("manyrows-data")
for k,c,lab in [("different",green,"Two different tunings"),("same",orange,"All tunings alike")]:
    ay.plot([float(d["t"]) for d in r],[100*float(d[k]) for d in r],lw=2.5,label=lab,color=c)
ay.legend(frameon=False,fontsize=9,loc="upper left")
ay.set_ylim(-.035,.75)
ay.set_xlim(-10,12)
ay.set_ylabel("Squared overlap (%)")
ay.set_xlabel("Common stop time")
ay.set_title("Where the three-photon wave can be seen",pad=14,fontsize=11)
fig.savefig(ROOT/"manyrows.png",dpi=180)
