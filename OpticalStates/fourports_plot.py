"""45F. Joint-record obstruction and a conventional calibration."""
from common import read,style,blue,orange,gray,green,ROOT
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.55))
s=read("fourports-data")
get=lambda key:np.array([float(r[key]) for r in s])
a.plot(get("t"),get("coincidence"),color=orange,lw=2,label="Two halves both report")
a.plot(get("t"),get("bound"),color=blue,lw=2,label="Upper bound using quarters")
a.fill_between(get("t"),get("coincidence"),get("bound"),color=orange,alpha=.14)
a.set(xlabel="Fraction of input sent to the test",ylabel="Coincidence probability",xlim=(0,1),ylim=(-.01,.32))
a.set_title("Two-way consistency can fail at four",weight="bold",fontsize=12,loc="left")
a.legend(loc="upper left",frameon=False,fontsize=9)
r=read("fourports-count")
for i,(tag,c,label) in enumerate([("one",blue,"One photon"),("mixed",orange,"10% two-photon trials")]):
    row=next(q for q in r if q["case"]==tag and q["t"]=="1" and float(q["dark"])==.002)
    vals=[100*float(row[k]) for k in ("blank","single","multi")]
    bars=b.bar(np.arange(3)+(i-.5)*.35,vals,width=.34,color=c,label=label)
    b.bar_label(bars,fmt="%.2f",fontsize=9,padding=3)
b.set(xticks=[0,1,2],xticklabels=["No clicks","One","Two or more"],ylabel="Share of all trials (%)",ylim=(0,105))
b.set_title("What four ordinary detectors record",weight="bold",fontsize=12,loc="left")
b.legend(loc="upper left",frameon=False,fontsize=9)
for ax in (a,b):ax.grid(axis="y",alpha=.13)
fig.tight_layout(pad=1.2,w_pad=1.7)
fig.savefig(ROOT/"fourports.png",dpi=180)
