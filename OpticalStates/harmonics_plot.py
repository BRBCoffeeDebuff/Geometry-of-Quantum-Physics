"""Compare coverage and sensitivity for three practical preparation choices."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,blue,orange,green,gray
from harmonics import power
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.15))
fig.subplots_adjust(left=.092,right=.97,top=.73,bottom=.22,wspace=.36)
fig.text(.048,.91,'How well does a single pulse check six colors?',size=17,weight='bold')
fig.text(.048,.833,'Three shapes have the same total action. A small share makes a wrong energy step on that harmonic harder to see.',size=10.5)
k=np.arange(1,7)
for i,(h,label,col) in enumerate([(.6,"Disk 0.6",blue),(.8,"Disk 0.8",orange),(0,"Equal shares",green)]):
    p=power(h,6) if h else np.ones(6)
    p=p/p.sum()
    a.bar(k+(i-1)*.24,100*p,width=.22,label=label,color=col)
    score=np.exp(-.75-.1875*p)-np.exp(-.25)*np.exp(-.5-.25*p)
    b.plot(k,score,'-o',lw=2,color=col,label=label)
a.set_title("Action in each harmonic",loc='left',size=12)
a.set_xlabel("Harmonic")
a.set_xticks(k)
a.set_ylabel("Share of the pulse (%)")
a.legend(frameon=False,loc='upper right',fontsize=10)
b.axhline(0,color=gray,lw=1)
b.axhspan(0,.002,color='#edf0f4')
b.set_ylim(-.0006,.012)
b.set_title("If that harmonic pays twice",loc='left',size=12)
b.set_xticks(k)
b.set_xlabel("Harmonic with the wrong step")
b.set_ylabel("Excess above the common-step prediction")
fig.text(.048,.054,"All inputs are restricted to six harmonics and normalized again. Gray shows where the assumed calibration uncertainty can hide the error.",size=9.7,color=gray)
fig.savefig(ROOT/'harmonics.png',dpi=180)
