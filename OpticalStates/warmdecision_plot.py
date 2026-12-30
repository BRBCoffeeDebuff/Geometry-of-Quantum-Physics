"""47N. Energy of deciding a sign at positive temperature."""
import matplotlib.pyplot as plt
from common import ROOT,style,read,blue,orange,green,gray
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,4.65))
r=[z for z in read("warmdecision-data") if float(z['g'])==2]
x=[float(z['A']) for z in r]
for key,col,label in [('hom_fixed',gray,'One fixed quadrature reading'),
                      ('quantum',orange,'Pilot and count'),
                      ('hom_stop',blue,'Stop on enough evidence'),
                      ('lower',green,'Quantum lower bound')]:
    a.semilogx(x,[float(z[key])/float(z['lower']) for z in r],'.-',c=col,label=label,lw=2.3)
a.set_title("Which design uses less signal energy?",loc='left',weight='bold',fontsize=11.7)
a.set(xlabel="Negative log of allowed error",ylabel="Cost divided by lower bound",ylim=(.78,6.9))
a.legend(frameon=False,loc="upper center",ncol=2,fontsize=8.8,columnspacing=1.)
p=[z for z in read('warmdecision-round') if int(z["g"])==2]
x=np.arange(1,4)
for key,c,delta,t in [('error',orange,-.18,'Eventual wrong sign'),
                      ('timeout5',blue,.18,'No answer after five rounds')]:
    b.bar(x+delta,[float(z[key])*100 for z in p],width=.35,label=t,color=c)
b.axhline(1,c=green,ls=':',lw=2)
b.set_xticks(x)
b.set(ylabel="Percent of all starts",xlabel="Minimum count needed to accept",ylim=(0,3.75))
b.legend(loc="upper right",fontsize=9.4,frameon=False)
b.set_title("Greater confidence can mean more retries",loc="left",weight="bold",fontsize=11.7)
fig.tight_layout(pad=1.45)
fig.savefig(ROOT/"warmdecision.png",dpi=180)
