"""42S. Necessary noise and local energy comparisons."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,ink,blue,green,orange,gray

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.9,4.85))
fig.subplots_adjust(left=.078,right=.974,bottom=.18,top=.75,wspace=.31)
fig.text(.043,.91,"Adding a Gaussian background changes two different tests",fontsize=16.5,color=ink,weight="bold")
for x,y,col,label in [(2*np.pi,1.,gray,"Full turn, y = 1"),(2*np.pi,2.,blue,"Full turn, y = 2"),
                      (5.695,1.98,orange,"Adjusted turn, y = 1.98")]:
    r=[d for d in read("noisefloor-data") if d["n"]=="40" and float(d["y"])==y]
    ax.semilogx([float(d["L"]) for d in r],[float(d["bound"]) for d in r],color=col,
                marker="o",lw=2,ms=4,label=label,base=2)
ax.set_xticks([2,8,32,128,512],["2","8","32","128","512"])
ax.set_ylim(-.03,.51)
ax.axhline(.4451393,ls=":",color=orange)
ax.set_ylabel("Minimum added variance from each bound")
ax.set_xlabel("Logarithm of the ratio of time scales")
ax.set_title("Necessary for a canonical state",fontsize=11.5,pad=12)
ax.legend(frameon=False,loc="lower right",fontsize=9)
r=read("noisefloor-energy")[0]
e=np.geomspace(1.e-5,.05,100)
ay.semilogx(e,np.exp(-1)-2*np.sqrt(e*float(r["number_bound"])/1.e-5),color=blue,lw=2.5,
           label="Lower bound at finite energy")
ay.axhline(float(r["paired"]),color=orange,lw=2,label="Pairs plus one vacuum variance")
ay.axhline(np.exp(-1),color=green,ls="--",label="Vacuum")
ay.scatter([.001],[float(read("noisefloor-energy")[2]["lower"])],s=40,color=blue)
ay.set_ylabel("Mean cosine on a triangular gate")
ay.set_xlabel(r"Gate half-width × energy budget / $\hbar$")
ay.set_title("Zooming in on one pulse",fontsize=11.5,pad=12)
ay.legend(frameon=False,loc="lower left",fontsize=9)
ay.set_ylim(-.035,.412)
fig.savefig(ROOT/"noisefloor.png",dpi=180)
