import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,gray,green
style(plt)
D=read("onecalibration-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
x=np.linspace(0,1,1001)
for val,c in [(1,blue),(.43,green),(0,orange)]:
    v=[r for r in D if r["case"]=="frame" and float(r["fraction"])==val]
    a.plot(x,x*(1-x)*val,color=c,lw=1.8,label={1:"Whole receipts",.43:"43% whole, 57% continuous",0:"Fixed continuous powers"}[val])
    a.scatter([float(r["p"]) for r in v],[float(r["variance"]) for r in v],s=8,color=c)
a.axvline(.7,color=gray,lw=1,ls="--")
a.set(xlabel="Mean share at a detector",ylabel="Receipt variance",xlim=(0,1),ylim=(-.01,.26),title="Four or more modes share one coefficient")
a.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,.1),fontsize=9)
v=[r for r in D if r["case"]=="three"]
b.plot(x,abs(x-np.rint(10*x)/10),color=orange,lw=1.5)
b.scatter([float(r["p"]) for r in v],[float(r["fraction"]) for r in v],s=6,color=orange)
b.scatter([.7,.15],[0,.05],s=48,color=blue,zorder=4)
b.annotate("Calibration passes",(.7,0),(.54,.061),arrowprops=dict(arrowstyle="->",color=gray),fontsize=9)
b.annotate("5% half receipts",(.15,.05),(.02,.061),arrowprops=dict(arrowstyle="->",color=gray),fontsize=9)
b.set(xlabel="Mean share at a detector",ylabel="Probability of receiving half a unit",xlim=(0,1),ylim=(-.003,.068),title="Three modes admit a counterexample")
fig.savefig(ROOT/"onecalibration.png",dpi=180)
