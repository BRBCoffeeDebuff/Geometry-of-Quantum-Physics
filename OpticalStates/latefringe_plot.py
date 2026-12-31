import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green
style(plt)
D=[r for r in read("latefringe-data") if r["strength"]=="0.6"]
fig,ax=plt.subplots(figsize=(7.35,4.2),layout="constrained")
x=[0]+[float(r["fringe"]) for r in D]
y=[.42]+[float(r["bound"]) for r in D]
ax.fill_between(x,y,.515,color=green,alpha=.11)
ax.plot(x,y,color=blue,lw=2.3)
ax.scatter(x[1::3],[float(r["relaxed"]) for r in D[::3]],color=orange,s=22,zorder=4)
ax.text(.075,.406,"Less movement here conflicts\nwith the meter assumptions",color=blue,fontsize=10,va="top")
ax.text(.055,.428,"Wait and jump",color=green,weight="bold")
ax.text(.76,.504,"Follow the posterior",ha="right",color=green,weight="bold")
ax.set(xlabel="Required phase contrast after the first probe",ylabel="Least mean movement in two steps",
       title="The same three readings, with a phase check on other runs",
       ylim=(.375,.518),xlim=(-.01,.84))
ax.grid(alpha=.13)
fig.savefig(ROOT/"latefringe.png",dpi=165)
