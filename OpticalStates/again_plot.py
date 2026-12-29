"""What an independent repeat test excludes."""
import numpy as np
from common import ROOT,read,style,blue,orange,gray,green
from matplotlib import pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,5.3))
fig.subplots_adjust(top=.735,left=.16,right=.976,bottom=.23,wspace=.33)
fig.text(.046,.91,"When does reading the meter twice help?",weight="bold",size=17)
fig.text(.046,.83,"Fresh probes can expose random payments. Replaying a saved answer can imitate a perfectly repeatable measurement.",size=10.5)
data=[r for r in read("again-data") if r['L']=='32']
names=['One unit','Zero or two','Continuous','Light removed','Answer copied','Even rounding']
vals=[float(r['T']) for r in data]
y=np.arange(6)
a.barh(y,vals,color=[green,blue,blue,orange,orange,orange],height=.55)
for j,v in enumerate(vals):
    a.text(v+.006,j,f"{v:.3f}" if v else "0",va='center',fontsize=10)
a.set_xlim(0,.323)
a.set_yticks(y,names)
a.invert_yaxis()
a.set_xlabel("Mean squared difference of scores")
a.set_title("One pulse, two readings",loc='left',size=12)
x=np.linspace(0,1,401)
p,q=.625,.53125
z=np.arange(70)[:,None]
best=np.min((p**z-x)**2+q**z-p**(2*z),axis=0)
b.plot(x,best,color=blue,lw=2,label='Best second preparation')
b.plot(x,np.minimum((1-x)**2,x*x*(1-p*p/q)),color=orange,lw=2,ls='--',label='Guaranteed minimum')
b.set_xlabel("First score (blank = 1)")
b.set_ylabel("Expected squared difference")
b.set_xlim(0,1)
b.set_ylim(-.004,.161)
b.set_title("If each excitation pays zero or two",loc='left',size=12)
b.legend(frameon=False,fontsize=9.4,loc='upper left')
fig.text(.046,.062,"Scores are 2 raised to minus the reported energy. The two zero-error imitations at bottom left fail a control or require a hidden channel.",size=9.9,color=gray)
fig.savefig(ROOT/'again.png',dpi=180)
