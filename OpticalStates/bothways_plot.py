"""46M. The opposite delay exposes a hidden basis error."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.8))
r=read("bothways-data")
x=[float(i['routing']) for i in r]
for k,c,lab in [('forward',orange,'Original or orthogonal input'),('conjugate',green,'Opposite local phase')]:
    a.loglog(x,[float(i[k]) for i in r],c=c,lw=2.6,label=lab)
a.scatter([.1,.1],[.0001,.0199],c=[orange,green],s=45)
a.text(.084,.029,"1.99%",ha="right",color=green)
a.text(.14,.000036,"0.01%",ha="center",color=orange)
a.set(xlim=(.001,.32),ylim=(1.e-13,1),xlabel="Worst routing error",ylabel="Failure probability")
a.set_title("A tilt that hides from the first test",loc="left",weight="bold",fontsize=12)
a.legend(frameon=False,fontsize=9.5,loc="lower right")
q=np.geomspace(1.e-7,.001,160)
s=np.sqrt(q)
eta=np.sqrt(2)*s+q
B=(1+2*np.sqrt(2))*np.sqrt(2)*eta+4*eta
h=2*B/np.pi
imag=B/2+1.5*np.sqrt(s*B)
L=h+np.sqrt(h*h+(h+np.sqrt(2)*s)**2+imag**2)
b.loglog(q,L,label='All inputs, upper bound',color=blue,lw=2.5)
b.loglog(q,2*np.sqrt(2)*s,label='Balanced input, middle-half bound',color=green,lw=2.5)
b.loglog(q,s,label='Routing error still possible',color=gray,ls='--',lw=2)
for row in read("bothways-test"):
    b.scatter([float(row['bad_limit'])]*2,[float(row['law']),float(row['inside'])],c=[blue,green],s=39)
b.set(ylim=(.0002,1.2),xlim=(1.e-7,.001),xlabel="Allowed failure probability in each setting",
      ylabel="Fractional error or probability")
b.legend(frameon=False,fontsize=9,loc='upper left')
b.set_title("Four checks give a square-root bound",loc="left",weight="bold",fontsize=12)
fig.tight_layout(pad=1.4,w_pad=2)
fig.savefig(ROOT/"bothways.png",dpi=180)
