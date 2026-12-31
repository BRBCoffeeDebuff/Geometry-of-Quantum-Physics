"""52X. The number of paths changes the preferred zero."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,blue,orange,green,gray,style
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
rows=read("fourpaths-data")
for m,c,label in [(2,orange,"Two paths"),(3,blue,"Three paths"),(4,green,"Four paths")]:
    r=[i for i in rows if int(i["m"])==m]
    a.plot([float(i["shift"]) for i in r],[float(i["energy"]) for i in r],color=c,lw=2.3,label=label)
a.set(xlabel="Order added to every path",ylabel="Mean total boundary energy",title="The preferred offset changes with the array")
a.scatter([-1,0],[4/3,2],c=[orange,green],zorder=4)
a.legend(frameon=False,loc="upper center",ncol=3,fontsize=9)
a.set_ylim(1.15,4.6)
r=[i for i in rows if float(i["shift"])==-1]
x=[int(i["m"]) for i in r]
b.bar([str(i) for i in x],[float(i["energy"])-2 for i in r],color=[orange,blue,green,green,green,green])
b.axhline(0,color=gray,lw=.8)
b.text(1,.35,"tie",color=blue,ha="center")
b.set(xlabel="Number of paths",ylabel="Extra cost of subtracting one",title="The signed alternative becomes expensive")
fig.savefig(ROOT/"fourpaths.png",dpi=180)
