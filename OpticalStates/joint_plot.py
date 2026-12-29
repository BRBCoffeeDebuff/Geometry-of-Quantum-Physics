"""Show the missed split and the cost of certification with one subdivision."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,gray,blue,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,5.2))
fig.subplots_adjust(left=.08,right=.964,top=.73,bottom=.225,wspace=.32)
fig.text(.045,.905,"Does one payment reach two receivers?",fontsize=17,weight="bold")
fig.text(.045,.83,"Both models give the same total on a 70/30 split. Watching each receiver separately reveals the difference.",size=11)
r=[x for x in read('joint-data') if x['p']=='0.7' and x['t']=='1']
x=np.arange(4)
for i,c,title in [(0,blue,'One recipient'),(1,orange,'20% shared')]:
    y=[float(r[i][k]) for k in ('blank','one_total','b2','both')]
    bars=a.bar(x+(2*i-1)*.185,y,.35,color=c,label=title)
    a.bar_label(bars,fmt='%.3f',padding=2,size=8.5)
a.set_ylim(0,.96)
a.set_ylabel("Probability per launch")
a.set_xticks(x,['All\nblank','One unit\nin total','Port 2\nblank','Both\npositive'])
a.legend(frameon=False,loc='upper left',ncol=2,fontsize=10)
a.set_title("Full records at strength one",loc='left',size=12)
s=read('joint-bias')
for e,c,label,mark in [(0,blue,'Exact averages','o'),(1e-5,green,'Uncertainty 0.00001','D'),(1e-4,orange,'Uncertainty 0.0001','^')]:
    u=[row for row in s if float(row['interval'])==e]
    b.loglog([int(row['M']) for row in u],[float(row['certificate']) for row in u],
             marker=mark,lw=2,color=c,label=label,ms=5)
b.set_xticks([1,4,16,64,256,1024,4096],['1','4','16','64','256','1,024','4,096'])
b.minorticks_off()
b.set_ylim(.002,1.4)
b.set_xlabel("Identical pieces in the subdivision")
b.set_ylabel("Upper bound on mismatch probability")
b.set_title("How strong is the check on an ideal device?",loc='left',size=12)
b.legend(frameon=False,loc='lower left',fontsize=9)
fig.text(.045,.042,"Left events overlap. Right panel allows a total discrepancy of 0.2 units across the two ports and assumes independent pieces.",color=gray,size=10)
fig.savefig(ROOT/'joint.png',dpi=180)
