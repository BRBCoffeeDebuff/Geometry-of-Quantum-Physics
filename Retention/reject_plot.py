"""31T. Measurements, energy budgets and the first accepted slot."""
from common import ROOT,read,style,ink,gray,green,blue,orange
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.9,6),gridspec_kw=dict(width_ratios=(1.1,1)))
fig.subplots_adjust(left=.108,right=.963,bottom=.24,top=.715,wspace=.30)
fig.text(.04,.92,"What can the rejected light tell us in two ticks?",weight="bold",size=16)
fig.text(.04,.84,"At the first tick the pair carries 80% of its energy. By the second tick 80% of the whole pair has been rejected.",color=gray)
rows = read("reject-pulses")[:3]
x = np.array([2,1,0])
left = np.zeros(3)
for key,label,col,fg in (("reject0","Rejected at tick 1",blue,"white"),
                         ("reject1","Rejected at tick 2","#83b5da",ink),
                         ("rest","Room left","#d6e7e4",ink)):
    t = 1-left if key=="rest" else np.array([float(v[key]) for v in rows])
    a.barh(x,t,left=left,color=col,height=.48,label=label)
    for j,y in enumerate(x):
        if t[j]>.01:
            a.text(left[j]+t[j]/2,y,f"{100*t[j]:g}%",ha="center",va="center",color=fg,size=10)
    left += t
a.set(xlim=(0,1),yticks=x,yticklabels=["One flash","Pair","Sign flip"],ylim=(-.57,2.57))
a.xaxis.set_major_formatter(PercentFormatter(1))
a.set_title("Energy budget for the first device",loc="left",weight="bold",size=12,pad=15)
a.legend(loc="lower left",ncol=3,frameon=False,fontsize=8.6,bbox_to_anchor=(-.15,-.29),handlelength=1,columnspacing=1)
data = read("reject-delays")[:4]
t = np.arange(len(data))
for k,(key,name,col) in enumerate((("prompt","Earliest",green),("extra","Extra mixer",blue),("later","Added delay",orange))):
    y = np.array([float(r[key]) for r in data])
    b.bar(t+(k-1)*.24,y,color=col,width=.224,label=name)
    b.text((k-1)*.24,y[0]+.009,f"{100*y[0]:g}%",ha="center",size=9,color=col)
b.set(xticks=t,xticklabels=t+1,ylim=(0,.30),xlim=(-.52,3.5),yticks=[0,.1,.2,.3],xlabel="Arrival tick")
b.yaxis.set_major_formatter(PercentFormatter(1))
b.set_title("Accepted share of a single flash",loc="left",weight="bold",size=12,pad=15)
b.legend(frameon=False,loc="upper right",fontsize=9.2)
fig.text(.04,.055,"The three devices have identical rejection data through tick 2. Only the first delivers the maximum possible 20% ÷ 80% = 25% immediately.",size=10,color=gray)
fig.savefig(ROOT/"reject.png",dpi=180)
