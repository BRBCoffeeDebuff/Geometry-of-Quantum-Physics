"""Preparation cost and what comparisons of the outgoing pulse can certify."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.1))
fig.subplots_adjust(left=.079,right=.967,top=.72,bottom=.215,wspace=.3)
fig.text(.047,.91,"Did the flag leave the right pulse behind?",size=17,weight="bold")
fig.text(.047,.828,"Weak pulses approach the desired state only if the flag is reliable. A separate wave comparison checks the output.",size=11)
x=np.geomspace(.001,1,350)
for f,c,l in [(0,blue,"One excitation given ideal flag"),(.001,orange,"One given flag with 0.1% false rate")]:
    y=x/(np.expm1(x)+f)
    a.semilogx(x,y,lw=2.5,color=c,label=l)
a.plot(x,-np.expm1(-x),color=gray,ls='--',lw=2,label='Ideal success rate per launch')
a.set_title('State quality and preparation rate',loc='left',size=12)
a.set_xlabel("Incident strength")
a.set_ylabel("Probability")
a.set_xlim(.001,1)
a.set_ylim(0,1.06)
a.legend(loc='lower left',fontsize=9,frameon=False,bbox_to_anchor=(0,.25))
rows=[r for r in read("herald-data") if r["t"]=="0.1"]
s=[float(row['s']) for row in rows]
for k,c,l,m in [('score',blue,'Ideal outgoing score','o'),
                ('classical_max',orange,'Highest score for random waves','^'),
                ('overlap_lower',green,'Guaranteed overlap from the score','s')]:
    b.plot(s,[float(row[k]) for row in rows],lw=2.4,marker=m,color=c,label=l)
b.set_ylim(0,1.06)
b.set_xlim(.01,1.04)
b.set_xticks(s)
b.set_xlabel("Strength of the comparison wave")
b.set_ylabel("Score or overlap")
b.set_title('Test after success at incident strength 0.1',loc='left',size=12)
b.legend(loc='lower left',frameon=False,fontsize=9)
fig.text(.047,.043,"The blue curve beats the random-wave limit on the right. Converting the score to an overlap also requires the probability geometry.",fontsize=9.5,color=gray)
fig.savefig(ROOT/'herald.png',dpi=180)
