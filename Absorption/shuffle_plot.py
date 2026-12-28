"""30O. A common interval conceals brightness tags at the cost of light."""
from common import ROOT,read,style,ink,blue,green,orange,gray
from shuffle import optical,ceiling
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,4.7))
for i,x in enumerate((-.080,-.082,-.084)):
    a.barh(2-i,.08,left=x,height=.48,color=orange)
    a.barh(2-i,.076,left=-.08,height=.48,color=green)
a.set(xlim=(-.088,.004),ylim=(-.92,2.85),yticks=(2,1,0),yticklabels=["Pair AB","Pair AC","Pair AD"],
      xlabel="Log energy relative to the brightest input",xticks=[-.08,-.06,-.04,-.02,0])
a.set_title("What reaches station A",fontweight="bold",loc="left",pad=13)
a.text(-.042,2.48,"95% shared by all three settings",ha="center",color=green)
a.text(-.042,-.64,"Orange ends can still reveal the partner",ha="center",color=orange,fontsize=10)
L=np.geomspace(.002,1,250)
opt=np.array([optical(v) for v in L])
b.plot(L,opt[:,0]-opt[:,2],color=blue,lw=2.3,label="Conventional counting")
b.plot(L,[ceiling(v) for v in L],color=green,lw=2.3,label="Local field ceiling")
r=[t for t in read("shuffle-data") if float(t["L"])>0]
b.scatter([float(t["L"]) for t in r],[float(t["partition"]) for t in r],s=25,color=ink,zorder=3)
b.set(xscale="log",xlim=(.002,1.05),ylim=(.4,1.04),xlabel="Range of log attenuation",ylabel="Mean score",
      xticks=[.004,.01,.04,.08,.2,1.],xticklabels=[".004",".01",".04",".08",".2","1"])
b.axvline(.08,color=gray,ls=":",ymax=.58)
b.text(.08,.79,"Planned test",ha="center",color=gray)
b.set_title("Too much attenuation loses the gap",fontweight="bold",loc="left",pad=13)
b.legend(loc="upper right",frameon=False,fontsize=10)
fig.subplots_adjust(left=.078,right=.98,wspace=.26,top=.86,bottom=.17)
fig.savefig(ROOT/"shuffle.png",dpi=180)
