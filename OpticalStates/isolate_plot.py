"""Read the saved clock trials and compare two notions of quarter turn."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,ink,orange,blue,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.8),gridspec_kw={"width_ratios":[1.14,1]})
fig.subplots_adjust(left=.075,right=.975,top=.76,bottom=.21,wspace=.31)
fig.text(.055,.91,"A quarter turn and a quarter-period delay part company",weight="bold",size=17)
fig.text(.055,.84,"A known cosine enters the clock sequence. The target doubles its amplitude and leaves every other frequency alone.",size=11)
rows={x["control"]:x for x in read("isolate-controls") if x["modes"]=="512"}
for i,(label,col) in enumerate([("one clock",gray),("delay",orange),("common turn",green)]):
    y=[float(rows[label][k]) for k in ("cos1","cos3")]
    rect=a.bar(np.arange(2)+(i-1)*.27,y,width=.245,label=label,color=col)
    a.bar_label(rect,labels=[f"{v:.3f}" if abs(v)>.001 else f"{v:.4f}" for v in y],
                fontsize=10,padding=4,color=col)
a.set_xticks([0,1],["Fundamental","Third harmonic"])
a.set_ylim(-1,2.42)
a.set_ylabel("Signed amplitude")
a.axhline(0,lw=.7,color=gray)
a.legend(frameon=False,loc="upper right",fontsize=10)
q=[x for x in read("isolate-data") if x["modes"]=="96" and x["gain"]=="2"]
for col,tag,name in [(blue,"ordinary","Full steps"),(green,"symmetric","Symmetric steps")]:
    b.loglog([int(x["cycles"]) for x in q],[float(x[tag]) for x in q],"-o",color=col,label=name)
b.set_xticks([1,2,4,8,16,32,64],["1","2","4","8","16","32","64"])
b.grid(axis="y",which="major",alpha=.2)
b.legend(frameon=False,fontsize=10)
b.set_ylabel("Trace norm of the error")
b.set_xlabel("Cycles")
fig.text(.055,.045,"Left   •   Simulated output after eight cycles or a single bare clock.        Right   •   Error across both quadratures of 96 modes.",color=gray,fontsize=10)
fig.savefig(ROOT/"isolate.png",dpi=180)
