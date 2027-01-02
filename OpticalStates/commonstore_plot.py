import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,orange,green,gray,ROOT,read

style(plt)
q=[x for x in read("commonstore-data") if x["d"]=="2"]
fig,(a,b)=plt.subplots(1,2,figsize=(11.1,4.3),layout="constrained")
a.axhline(1,color=gray,label="Independent, exact",ls="--")
xx=[int(t["L"]) for t in q]
a.plot(xx,[float(t["floor"]) for t in q],".-",color=orange,label="Proved lower bound")
a.plot(xx[1:],[float(t["mean"]) for t in q[1:]],"o-",color=blue,label="Shared ladder")
a.scatter([1],[float(q[0]["mean"])],s=60,color=green,label="One-step optimum",zorder=4)
a.set(xscale="log",xticks=[1,2,4,8,16,32],xticklabels=[1,2,4,8,16,32],ylim=(.45,1.05),
      xlabel="Total shared energy in steps",ylabel="Mean photons emitted",title="Transmitting a qubit perfectly")
a.legend(frameon=False,loc="center right",fontsize=9)
for i,c,label in [(0,orange,"No photon"),(1,blue,"One photon")]:
    b.bar([i],[float(q[0]["vacuum" if i==0 else "mean"])],width=.58,color=c)
b.set(xticks=[0,1],xticklabels=["No photon","One photon"],ylim=(0,.72),
      ylabel="Probability",title="At one step of shared energy")
for i,h in enumerate([.4,.6]):
    b.text(i,h+.02,f"{h:.0%}",ha="center")
fig.savefig(ROOT/"commonstore.png",dpi=180)
