"""A single record, many first decisions and measurement contrast."""
from math import log,cosh
import numpy as np
from scipy.special import erf
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT
from watch import first, probe, coordinate, SEED

ink,green,blue,orange,gray="#163348","#007466","#305996","#b34824","#526773"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.5,5.9))
fig.subplots_adjust(left=.053,right=.979,bottom=.234,top=.707,wspace=.305)
fig.text(.044,.895,"How quickly can a receiver decide?",size=21,weight="bold")
fig.text(.045,.825,"Start with a 75% share in path A. Stop at 90% confidence. Compare receivers that erase interference at the same rate.",size=12.2,color=gray)
rng = np.random.default_rng(SEED+1)
h = coordinate(.9)/24
op,gain,_ = probe(h)
dt = -log(gain)
t = np.arange(1+int(1/dt))*dt
for j in range(24):
    prob = .75
    ps = [prob]
    for _ in t[1:]:
        v = np.array([prob,1-prob])
        up = np.diag(op[0])**2
        v *= up if rng.random()<up@v else 1-up
        prob = v[0]/sum(v)
        ps.append(prob)
        if min(prob,1-prob)<=.100000001:
            break
    col = green if ps[-1]>.5 else orange
    ax.plot(t[:len(ps)],ps,color=col,lw=1.,alpha=.58)
    ax.scatter(t[len(ps)-1],ps[-1],color=col,s=15,zorder=5)
for y,lab,c in [(.9,"Choose A",green),(.1,"Choose B",orange)]:
    ax.axhline(y,color=c,ls=":",lw=1.35)
    ax.text(.99,y+(.03 if y>.5 else -.082),lab,color=c,ha="right",size=10,weight="bold")
ax.set_title("Individual probe records",weight="bold",pad=15,loc="left")
ax.set_ylabel("Inferred probability of A")
ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1])
x = np.linspace(.002,1.,500)
out = np.array([first(.75,.1,s)[0] for s in x])
bx.plot(x,out[:,1],lw=2.5,color=green)
bx.plot(x,out[:,0],lw=2.5,color=orange)
bx.plot(x,out[:,2],lw=2.5,color=blue)
bx.axvline(.5,color=gray,lw=1.2,ls=":")
for j,dy,col,lab in [(1,.137,green,"A"),(0,-.075,orange,"B"),(2,.08,blue,"Open")]:
    y = first(.75,.1,.5)[0][j]
    bx.scatter(.5,y,color=col,s=27,zorder=6)
    bx.text(.555,y+dy,f"{lab}  {y:.1%}",size=10.3,color=col,weight="bold")
bx.set_title("All launches counted",loc="left",weight="bold",pad=15)
bx.set(xlim=(0,1),xticks=[0,.25,.5,.75,1])
cx.set_title("Can we tell the paths apart?",weight="bold",loc="left",pad=15)
for y,col in [(erf(np.sqrt(x)),green),(np.sqrt(1-np.exp(-2*x)),orange),(np.zeros_like(x),blue)]:
    cx.plot(x,y,color=col,lw=2.5)
cx.text(.11,.925,"One strong probe",color=orange,weight="bold")
cx.text(.96,.525,"Continuous limit",color=green,ha="right",weight="bold")
cx.text(.96,.06,"Phase noise only",color=blue,ha="right",weight="bold")
cx.set(xlim=(0,1),xticks=[0,.25,.5,.75,1])
for a in [ax,bx,cx]:
    a.set(ylim=(-.02,1.02),xlabel="Elapsed time in decay units",yticks=np.arange(6)/5)
    a.yaxis.set_major_formatter(PercentFormatter(1))
    a.grid(axis="y",lw=.6,color="#cedae1")
    a.set_axisbelow(True)
fig.text(.045,.085,"The last panel compares the largest difference in yes rates for definite A and B inputs. A strong probe changes the evidence in one jump.",size=10.8)
fig.text(.045,.04,"A decay unit is the time for interference amplitude to fall to 1/e of its initial value. Curves are predictions. The example records are simulated.",size=10.4,color=gray)
fig.savefig(ROOT/"watch.png",dpi=165)
