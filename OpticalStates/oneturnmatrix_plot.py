import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("oneturnmatrix-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.35),layout="constrained")
for kind,c,l in [("tilt",blue,"Rotate the active channel"),("spectator",green,"Disturb two spare channels")]:
    v=sorted([u for u in D if u["case"]==kind and u["depth"]=="8"],key=lambda x:float(x["arg"]))
    x=[float(u["cost"])-1 for u in v]
    a.plot(x,[float(u["distance"]) for u in v],lw=2.5,color=c,label=l)
    a.plot(x,[float(u["failure"]) for u in v],ls="--",color=c,lw=2)
a.plot([],[],color=gray,ls="--",label="Dashed lines include invalid counts")
a.set(xlabel="Excess surface cost",ylabel="Largest error across output bases",xlim=(0,.5),ylim=(0,.52),
      title="How much can a small disturbance change?")
a.legend(frameon=False,loc="upper left",fontsize=8.8)
b.bar([0,1],[.7,.3],width=.6,color=[blue,orange])
b.bar([2,3],[1,0],width=.6,color=[blue,orange])
b.bar([4,5],[0,1],width=.6,color=[blue,orange])
for x,t in [(.5,"Every drive"),(2.5,"70% of trials"),(4.5,"30% of trials")]:
    b.text(x,1.08,t,ha="center",fontsize=10)
b.axvline(1.5,color=gray,lw=.9)
b.set(xticks=range(6),xticklabels=["A","B"]*3,ylim=(0,1.2),
      ylabel="Share of one turn or one particle",title="The same means can hide different events")
b.text(.5,-.18,"Circulation",ha="center",transform=b.get_xaxis_transform())
b.text(3.5,-.18,"Filled electron levels",ha="center",transform=b.get_xaxis_transform())
fig.savefig(ROOT/"oneturnmatrix.png",dpi=180)
