"""One input, hidden arrow reuse and repeated preparations."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,read,ROOT,orange,blue,gray,green
style(plt)
fig,(a,b,c)=plt.subplots(1,3,figsize=(14,4.6),layout="constrained",width_ratios=[.82,1.18,1])
a.set_aspect("equal")
t=np.linspace(0,2*np.pi,241)
a.plot(np.cos(t),np.sin(t),color=gray,lw=1)
for j in range(6):
    col=[blue,orange][j%2]
    phi=j*np.pi/3
    for h in (1,-1):
        u=phi+h*np.pi/4
        a.scatter(np.cos(u),np.sin(u),s=60,color=col)
        if j==0:a.annotate("",xy=(np.cos(u),np.sin(u)),xytext=(0,0),arrowprops=dict(arrowstyle="->",lw=2.2,color=col))
a.annotate("",xy=(1,0),xytext=(0,0),arrowprops=dict(arrowstyle="->",lw=2,color=gray))
a.text(.27,.075,"45°",color=gray)
a.set_axis_off()
a.set_title("Two possible arrows per phase",weight="bold",fontsize=12)
a.text(0,-1.23,"Colors show the two triples",ha="center",fontsize=10)
rows={x["mode"]:x for x in read("thirdreader-mixes") if x["outputs"]=="3"}
u=np.arange(3)
for i,(k,col) in enumerate([("first_product",blue),("second_product",orange)]):
    b.bar(u+(i-.5)*.32,[float(rows[v][k]) for v in ["one","label","arrow"]],.32,
          color=col,label=["First triple","Second triple"][i])
b.axhline(0,color=gray,lw=1)
b.set_xticks(u,["One input\nthree outputs","Phase set\nthree times","Same arrow\nused again"],fontsize=10)
b.set(ylabel="Mean product of three exit signs",ylim=(-.3,.39))
b.text(0,.028,"Both 0",ha="center",fontsize=10)
b.legend(loc="upper center",ncol=2,fontsize=9,frameon=False,columnspacing=1)
b.set_title("Can a reading reveal the recipe?",weight="bold",fontsize=12)
r=read("thirdreader-robust")
c.plot([float(x["error"]) for x in r],[float(x["trine_TV"]) for x in r],color=green,lw=2.7)
c.scatter([0],[1],color=blue,zorder=3,clip_on=False)
c.annotate("Exact limit",xy=(0,1),xytext=(.004,.89),arrowprops=dict(arrowstyle="->",color=gray))
c.set(xlabel="Tolerance on calibrated moments",ylabel="Lower bound on hidden difference",ylim=(0,1),xlim=(0,.02))
c.set_xticks([0,.005,.010,.015,.020])
c.grid(axis="y",alpha=.15)
c.set_title("A conservative error bound",weight="bold",fontsize=12)
fig.savefig(ROOT/"thirdreader.png",dpi=180)
