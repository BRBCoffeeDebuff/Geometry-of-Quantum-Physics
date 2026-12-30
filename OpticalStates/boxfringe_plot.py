"""47J. The limiting coefficient and an erroneous finite-space shortcut."""
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
import numpy as np
style(plt)
p=read("boxfringe-data")
q=read("boxfringe-pair")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.7))
x=[int(r['L']) for r in p]
a.axhline(float(p[0]['target']),ls=":",c=gray,label="Limiting cost")
for c,key,title in [(green,'Lkin','Kinetic upper estimate'),(blue,'cost','Translation of that packet'),
                    (orange,'optimal','Best real overlap'),(gray,'wrong','Cut the generator first')]:
    a.plot(x,[float(r[key]) for r in p],'.-',lw=2,c=c,label=title)
b.axhline(float(p[0]['limit']),c=gray,lw=1.8,ls=":",label="Exact asymptotic rate")
for c,key,title in [(orange,'same','Use one local budget for the pair'),
                    (blue,'buffer','Allow extra room near the cutoff'),
                    (green,'full','Use both budgets, then project')]:
    b.plot(x,[float(r['ratio']) for r in q if r['design']==key],'.-',c=c,lw=2,label=title)
for ax in (a,b):
    ax.set_xscale('log',base=2)
    ax.set_xticks(x,[str(k) for k in x])
    ax.set_xlabel("Highest allowed excitation per receiver")
a.set_title("A false perfect return from truncation",loc="left",fontsize=11.8,weight="bold")
b.set_title("Two receivers can share a wider packet",loc="left",fontsize=11.8,weight="bold")
a.set_ylabel("Cutoff times loss of overlap")
b.set_ylabel("Negative log of rare term / √groups")
a.set_ylim(-.14,2.72)
b.set_ylim(2.5,5.9)
a.legend(loc="center right",bbox_to_anchor=(1,.29),fontsize=9,frameon=False)
b.legend(loc="upper left",frameon=False,fontsize=9)
fig.tight_layout(pad=1.4)
fig.savefig(ROOT/"boxfringe.png",dpi=180)
