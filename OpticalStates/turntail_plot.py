import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,gray,green
style(plt)
D=read("turntail-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
v=[r for r in D if r["case"]=="matched" and r["role"] in ("check","tail")][1:]
def col(key,w=v):
    return [float(r[key]) for r in w]
x=col("harmonic")
checks=[r for r in v if r["split"]]
a.axhline(59/75,color=orange,lw=2.5,label="Two clock readings")
a.fill_between(x,col("lo"),col("hi"),color=green,alpha=.2,label="Guaranteed interval from the surfaces")
a.plot(x,col("proxy"),color=green,lw=1.5)
a.scatter(col("harmonic",checks),col("split",checks),color=blue,s=17,label="Propagated levels",zorder=4)
a.set(xscale="log",xlim=(2,4096),ylim=(.43,1.03),xlabel="Cycles of the small ripple",ylabel="Mean probability of a clean split",title="The clocks stay fixed as the records change")
a.legend(frameon=False,fontsize=9,loc="lower right")
b.plot(x,col("mu"),lw=2.5,color=green,label="Mean holes")
b.plot(x,[float(r["energy"])-1 for r in v],lw=2.5,color=orange,label="Excess energy over the simple shifts")
b.plot(x,[6/(15**.5*u) for u in x],lw=2,color=blue,ls="--",label="Largest phase excursion (rad)")
b.set(xscale="log",yscale="log",xlim=(2,4096),xlabel="Cycles of the small ripple",ylabel="Dimensionless value",title="Less disturbance can still cost energy")
b.legend(frameon=False,loc="lower left",fontsize=9)
fig.savefig(ROOT/"turntail.png",dpi=180)
