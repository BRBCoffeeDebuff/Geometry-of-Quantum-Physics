"""Two limits of calibration by a continuum of displaced wave inputs."""
import matplotlib.pyplot as plt
from common import ROOT,read,style,gray,blue,green,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,5.05))
fig.subplots_adjust(left=.085,right=.966,top=.715,bottom=.225,wspace=.37)
fig.text(.052,.91,"A random reference can miss an exact setting",size=17,weight="bold")
fig.text(.052,.835,"Left   •   A rule that singles out zero displacement.         Right   •   Ordinary smoothing of a rapidly varying response.",size=11)
q=read("calibrate-null")
for parity,name,c in [(1,"Odd grid",orange),(0,"Even grid",green)]:
    z=[v for v in q if int(v["nodes"])%2==parity]
    a.plot([int(v["nodes"]) for v in z],[100*float(v["compensated"]) for v in z],"o-",color=c,label=name)
a.set_xscale("log")
a.set_yscale("symlog",linthresh=.0001)
a.set_xticks([1,2,4,8,16,32,64,128],[1,2,4,8,16,32,64,128])
a.set_yticks([0,.0001,.001,.01,.1,1,10],["0",".0001",".001",".01",".1","1","10"])
a.set_ylim(-.000025,20)
a.axhline(100*float(q[0]["atom_01"]),ls="--",color=blue,label="1% fixed at zero")
a.set_xlabel("Samples along each axis")
a.set_ylabel("Silence after compensation (%)")
a.legend(frameon=False,fontsize=10)
d=[v for v in read("calibrate-blur") if v["n"]=="512" and float(v["frequency"])<=12]
for k,c,t in [("raw",green,"Original contrast"),("blurred",blue,"After smoothing")]:
    b.semilogy([float(v["frequency"]) for v in d],[float(v[k]) for v in d],"o-",label=t,color=c)
b.set_xlabel("Oscillation frequency in reference units")
b.set_ylabel("Change in probability")
b.legend(frameon=False,loc="lower left",fontsize=10)
b.grid(alpha=.2)
fig.text(.052,.045,"The grid example is a restricted mathematical device. The smoothing example illustrates sensitivity of inversion without extra regularity.",fontsize=10,color=gray)
fig.savefig(ROOT/"calibrate.png",dpi=180)
