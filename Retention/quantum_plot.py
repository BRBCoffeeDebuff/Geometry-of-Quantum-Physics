"""Common field phase and a phase in one arm have different consequences."""
import numpy as np
import matplotlib.pyplot as plt
from common import style, read, gray, green, orange, blue, ROOT
from quantum import counts

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,5.7),gridspec_kw={"width_ratios":[1.16,1]})
fig.subplots_adjust(left=.075,right=.97,bottom=.22,top=.73,wspace=.28)
fig.text(.042,.91,"A phase shared by the whole experiment leaves no fringe",size=16,weight="bold")
fig.text(.042,.828,"The two interiors predict the same counts. A deliberate phase shift in one arm tests what the instrument can see.",color=gray)
t = np.linspace(-np.pi,np.pi,401)
def first(y):
    return counts(y)[[1,3]].sum()
a.plot(t,100*np.array([first(np.exp(1j*x)) for x in t]),color=orange,lw=2.8)
a.axhline(100*first(1.),color=blue,lw=2.4)
a.scatter([.12],[100*first(np.exp(.12j))],color=orange,zorder=5,s=45)
a.annotate("One arm",xy=(1.5,74),xytext=(.74,58),fontsize=10.5,weight="bold",color=orange,
           arrowprops=dict(arrowstyle="-",color=orange))
a.text(-2.96,42,"Overall phase",color=blue,weight="bold",fontsize=10.5)
a.set_xticks(np.linspace(-np.pi,np.pi,5),["−π","−π/2","0","π/2","π"])
a.set(ylim=(-3,80),xlim=(-np.pi,np.pi),ylabel="First detector click rate (%)",xlabel="Applied phase (radians)")
a.set_title("Which phase is being changed?",size=12,weight="bold",pad=14,loc="left")
tab = [r for r in read("quantum-count") if r["gate_ns"]=="10" and r["alpha"]=="0.0001"]
x = np.arange(4)
for i,(r,c,label) in enumerate(zip(tab,[blue,orange],["Either interior","Added 0.12 rad"])):
    y = [100*float(r[key]) for key in ("none","A_only","B_only","both")]
    b.bar(x+(i-.5)*.365,y,width=.35,color=c,label=label)
b.set_xticks(x,["Neither","A only","B only","Both"])
b.set(ylim=(0,52),ylabel="Outcomes per 100 launches",xlabel="Full record in a 10 ns gate")
b.legend(loc="upper center",fontsize=9.2,ncols=2,frameon=False,columnspacing=1.1)
b.set_title("Keep misses and pairs",size=12,weight="bold",pad=14,loc="left")
b.text(3,3.6,"≈ 0.29",size=9.6,ha="center",color=gray)
for ax in (a,b):
    ax.grid(axis="y",alpha=.18)
    ax.set_axisbelow(True)
fig.text(.042,.05,"The model includes 3% vacuum, 1% two-photon contamination, finite detection efficiency, recovery and dark counts.",size=10,color=gray)
fig.savefig(ROOT/"quantum.png",dpi=180)
