"""Compare indistinguishable reports with the field and pad tests."""
import numpy as np
import matplotlib.pyplot as plt
from common import style, ROOT, read, blue, orange, gray, green, ink
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5),gridspec_kw=dict(width_ratios=[1.4,1]))
fig.subplots_adjust(left=.173,right=.965,top=.73,bottom=.205,wspace=.33)
fig.text(.043,.91,"Where did the energy go?",size=18,weight="bold")
fig.text(.043,.83,"Each device reports the first arm 70% of the time and the second arm 30% of the time.",size=11)
data=read("outgoing-balance")
data=[r for r in data if r["time"]=='1' and r["rule"]!='delayed release']
a.set_title("One excitation at the receiver",loc="left",size=12)
a.set_xlim(-.5,3.5)
a.set_ylim(3.5,-.5)
for i,r in enumerate(data):
    for j,key in enumerate(["field","named","other","hidden"]):
        y=float(r[key]) if key!='other' else float(r['pad'])-float(r['named'])
        color=[blue,green,orange,orange][j] if y>.5 else "#eaf0f3"
        a.add_patch(plt.Rectangle((j-.474,i-.465),.948,.93,fc=color))
        a.text(j,i,'1' if y>.5 else '0',color='white' if y>.5 else gray,
               va="center",ha="center",weight="bold" if y>.5 else "normal",size=14)
a.set_xticks(range(4),["Outgoing\nlight","Named\npad","Other\npad","Hidden\nstore"])
a.set_yticks(range(4),["Correct capture","Routed across","Diverted","Passed through"])
a.tick_params(length=0)
for side in a.spines.values():
    side.set_visible(False)
b.set_title("Monitor on calibration pulses",loc="left",size=12)
x=np.linspace(0,1,201)
for leak,label,col in [(1,"Passes through",blue),(.1,"10% on first arm",orange),(0,"All three empty outputs",green)]:
    y=1-.999*np.exp(-x*(1 if leak==1 else .5*leak))
    b.plot(x,100*y,color=col,label=label,lw=2)
for r in read("outgoing-data"):
    if int(r["cutoff"])==24 and r["model"] in ["captured","pass","leak"] and float(r["efficiency"])==.6:
        b.scatter(.6,100*float(r["measured"]),facecolor=ink,s=22,zorder=3)
b.set_ylabel("Any monitor click (%)")
b.set_xlabel("Detection efficiency")
b.set_ylim(-3,69)
b.set_xlim(0,1)
b.legend(loc="upper left",frameon=False,fontsize=9)
fig.text(.043,.035,"A quiet optical output cannot identify the receiving pad. The right panel includes a 0.1% accidental rate.",color=gray,size=10)
fig.savefig(ROOT/"outgoing.png",dpi=180)
