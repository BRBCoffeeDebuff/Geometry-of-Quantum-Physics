"""A finite norm check catches an unresolved two-mode meter."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.2))
fig.subplots_adjust(left=.081,right=.965,top=.728,bottom=.218,wspace=.305)
fig.text(.045,.91,"A single wave shape can hide a faulty comparison",size=17,weight='bold')
fig.text(.045,.832,"The two responses agree on the original shape at every strength. A second shape reveals that one meter ignores the mode.",size=10.7)
rows=[r for r in read("orthogonal-data") if r["t"]=="0.1"]
for i,c,m,l in [(0,blue,'aligned','Prepared pulse'),(1,orange,'unresolved','Unresolved meter')]:
    sub=[r for r in rows if r["model"]==m]
    t=next(r for r in sub if r['s']=='1')
    a.bar(np.arange(2)+.35*i-.175,[float(t[k]) for k in ('original','orthogonal')],
          .35,color=c,label=l)
    b.plot([float(r['s']) for r in sub],[float(r['projection_square']) for r in sub],
           lw=2.5,color=c,marker='o',label=l)
a.set_xticks([0,1],['Original wave','Orthogonal wave'])
a.set_ylim(0,.465)
a.set_ylabel('Match probability after a flag')
a.legend(loc='upper center',ncol=2,fontsize=9,frameon=False)
a.set_title('Two shapes at probe strength one',loc='left',size=12)
b.axhline(1,color=gray,ls='--',lw=1.5)
b.text(.62,1.038,'Maximum for a preparation',size=9.5,color=gray)
b.set_xlabel("Strength of each probe")
b.set_ylabel("Minimum squared length required")
b.set_ylim(.3,2.)
b.set_title('What the nine readings require',loc='left',size=12)
b.set_xticks([.05,.25,.5,1,1.5])
fig.text(.045,.046,"Four phases per shape and one blank enter the length test. At strength 1.5 the faulty meter slips below the limit again.",color=gray,size=10)
fig.savefig(ROOT/'orthogonal.png',dpi=180)
