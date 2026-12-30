import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,orange,green,gray,ROOT,read

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.3),layout="constrained")
q=read("vacuumcap-data")
x=[int(t["L"]) for t in q]
for key,c,l in [("vacuum",blue,"Vacuum"),("one",gray,"One photon"),("burst",orange,"All available steps")]:
    a.plot(x,[float(t[key]) for t in q],lw=2,color=c,label=l)
a.set(xscale="log",xticks=[2,4,8,16,32,64],xticklabels=[2,4,8,16,32,64],xlabel="Occupied battery levels",ylabel="Probability",title="At the maximum possible vacuum rate",ylim=(0,.63))
a.legend(frameon=False,loc="upper center",fontsize=9,ncol=3)
data=[v for v in read("vacuumcap-events") if v["L"]=="8"]
for j,c,l in [("0",blue,"Logical zero"),("1",orange,"Logical one")]:
    z=[v for v in data if v["input"]==j]
    b.scatter([int(v["k"]) for v in z],[int(v["b"]) for v in z],color=c,s=50,label=l)
b.set(xticks=range(1,9),yticks=range(8),xlabel="Total energy in steps",ylabel="Remaining battery level",ylim=(-.5,8.8),title="Same battery statistics, different transfers")
b.legend(frameon=False,loc="upper left",ncol=2,fontsize=9)
fig.savefig(ROOT/"vacuumcap.png",dpi=180)
