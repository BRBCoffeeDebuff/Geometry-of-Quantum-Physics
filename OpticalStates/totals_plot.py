"""41N. The count penalty distinguishes interference from a rotation."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,orange,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,4.7))
fig.subplots_adjust(left=.074,bottom=.18,top=.77,right=.965,wspace=.32)
fig.text(.022,.91,"Count fluctuations rule out a false signal",weight="bold",fontsize=18)
a.set_title("Three independent rotations",loc="left",pad=11,fontsize=13)
D=read("totals-curve")
for key,label,color in [("sans_penalty","Ignoring fluctuations",orange),("score","Full test",blue)]:
    a.plot([float(x["x"]) for x in D],[float(x[key]) for x in D],color=color,lw=2.8,label=label)
a.axhline(0,c=ink,lw=.9,zorder=0)
a.scatter([1/3,1/3],[4/3,0],c=[orange,blue],zorder=5)
a.set(xlabel="Promotion chance for each orbital",xlim=(0,1),ylim=(-8.3,2.25),ylabel="Average score")
a.legend(loc="lower left",frameon=False)
b.set_title("Best score at each total count",loc="left",pad=11,fontsize=13)
D=[x for x in read("totals-sectors") if x["pairs"]=="3"]
hi=[max(float(x["measured"]) for x in D if int(x["upper"])+int(x["lower"])==n) for n in range(7)]
b.bar(range(7),hi,color=[green if i==3 else blue for i in range(7)])
b.axhline(0,c=ink,lw=.9)
for n,h in enumerate(hi):
    b.text(n,h+.18 if h>=0 else h-.20,format(round(h),"+d") if h else "0",
           va="bottom" if h>=0 else "top",ha="center")
b.text(2.65,-7,"Only the target reaches +2",ha="center",color=green,weight="bold")
b.set(xlabel="Particles in the six orbitals",ylim=(-12.6,3.6),xticks=range(7),ylabel="Maximum score")
fig.savefig(ROOT/"totals.png",dpi=180)
