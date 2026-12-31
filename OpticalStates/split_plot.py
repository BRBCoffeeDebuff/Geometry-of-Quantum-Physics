"""Fixed-point test and an unsharp response which passes at every amplitude."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,ink,orange,blue,green,gray
from split import pulse,extended
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.1))
fig.subplots_adjust(left=.097,right=.966,bottom=.21,top=.73,wspace=.32)
fig.text(.052,.91,'Can splitting the wave change the total reading?',size=17,weight='bold')
fig.text(.052,.833,'The same optical pulse goes to one meter or to two matched meters at half power. Add their readings before scoring.',size=10.5)
angles=np.linspace(0,2*np.pi,241)
M=extended(64,1)
def value(z):
    x=pulse(z,64)
    return (x.conj()@M@x).real
r=[value(z)-value(z/np.sqrt(2))**2 for z in np.exp(1j*angles)]
a.axhline(0,label='Usual energy',lw=2,color=blue)
a.plot(angles/np.pi,r,label='Alternative sharp energy',lw=2.4,color=orange)
a.set_xticks([0,.5,1,1.5,2],["0","π/2","π","3π/2","2π"])
a.set_xlabel("Phase of the incoming wave")
a.set_ylabel("Mean score, direct minus split")
a.set_ylim(-.046,.032)
a.legend(loc='lower center',fontsize=9.5,frameon=False)
a.set_title("An alternative that fails",loc='left',size=12)
x=np.linspace(0,3,150)
for name,key,k,col in [('One unit','unit',np.exp(-1),blue),('Zero or two','zero or two',(1+np.exp(-2))/2,green),('Random exponential','exponential',.5,orange)]:
    b.plot(x,np.exp(x*(k-1)),lw=2,color=col,label=name)
    for row in read('split-data'):
        if row['meter']==key and row['rate']=='1' and row['L']=='64' and row['input']=='real':
            b.scatter([1],[float(row['split'])],fc='white',ec=col,zorder=3,s=50,lw=2)
b.set_xlim(0,3)
b.set_xlabel("Mean input occupation")
b.set_ylabel("Mean score in either arrangement")
b.legend(frameon=False,fontsize=9.5)
b.set_title("Three responses that pass",loc='left',size=12)
fig.text(.052,.035,'Score = exp(−energy in calibrated units). All three rules on the right have the same average energy but different individual readings.',color=gray,size=10)
fig.savefig(ROOT/'split.png',dpi=180)
