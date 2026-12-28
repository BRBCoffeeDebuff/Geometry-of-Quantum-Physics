"""What the same record can bound, and the payment it cannot identify."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,ink,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.95))
fig.subplots_adjust(top=.72,bottom=.19,left=.085,right=.96,wspace=.34)
d=read("unit-bound")[0]
vals=[float(d[k]) for k in ("signal","spare","joint")]
a.bar([0,1,2],vals,width=.65,color=[blue,blue,green])
for x,v in enumerate(vals):
    a.text(x,v+.03,f"{100*v:.2f}%",ha="center",weight="bold",size=10)
a.set(ylim=(0,1),ylabel="Minimum probability",xticks=[0,1,2],
      xticklabels=["One in\nsignal","Zero in\nspare","Both\nconditions"])
a.set_title("What paired field data can certify",loc="left",pad=12,size=12)
d=[r for r in read("unit-receiver") if float(r["p"])==.95]
x=np.array([float(r["capture"]) for r in d])
b.plot(x,[float(r["paid"]) for r in d],marker="o",c=green,lw=2.5,label="Retained by detector")
b.plot(x,[float(r["dump"]) for r in d],marker="o",c=orange,lw=2.5,label="Hidden output")
b.axhline(.95,ls="--",lw=2.5,c=blue)
b.text(.5,.997,"Same 95% report rate",c=blue,weight="bold",ha="center")
b.set(xlim=(-.05,1.05),ylim=(-.05,1.14),xlabel="Capture probability",ylabel="Mean units per launch")
b.text(.02,.74,"Hidden output",color=orange,weight="bold",ha="left",bbox=dict(fc="white",ec="none",pad=1))
b.text(.43,.27,"Detector retains",color=green,weight="bold",bbox=dict(fc="white",ec="none",pad=1))
b.set_title("What identical reports can conceal",loc="left",pad=12,size=12)
for ax in a,b:
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.16)
fig.text(.05,.92,"An available excitation need not pay the lamp",weight="bold",size=16)
fig.text(.05,.835,"Left, conditional limits after four tests. Right, three energy-conserving receivers with the same reports.",c=gray)
fig.savefig(ROOT/"unit.png",dpi=180)
