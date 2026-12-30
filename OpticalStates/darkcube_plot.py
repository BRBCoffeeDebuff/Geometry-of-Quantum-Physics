"""49M. Local changes that leave all pairs alone, and the third angular degree of freedom."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from darkcube import poly,R,seven
from common import ROOT,style,blue,green,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.1,4.25),layout="constrained")
s=np.linspace(0,1,201)
a.plot(s,s*0+3/7,color=blue,label="One reader",lw=2.2)
a.plot(s,s*0+1/7,color=green,label="Any pair",lw=2.2)
a.plot(s,[seven(np.repeat(x,3))[-1]/7 for x in s],color=orange,label="Three readers",lw=2.2)
a.set(xlabel="Minus bias in the first instruction",ylabel="Probability all selected signs are minus",xlim=(0,1),ylim=(-.025,.50))
a.legend(loc="center left",frameon=False,fontsize=9)
a.set_title("Averaging seven instructions",weight="bold",fontsize=12)
x=np.linspace(-2*R/3,2*R/3,261)
for y,z,c,label in [(x*0,x*0,blue,"First dial alone"),(-x,x*0,gray,"Opposite turns on the first two"),
                    (-x,x,orange,"Move the third as well"),(x*0,x,green,"First and third together")]:
    p=poly(x,y,z,x*x,y*y,z*z)/(128*(1+x*x)*(1+y*y)*(1+z*z))
    b.plot(2*np.arctan(x)*1.e6,1.e9*p,lw=2,color=c,label=label)
b.set(xlabel="First dial change (microradians)",ylabel="Expected triples per billion launches",
      xlim=(-135,135),ylim=(-.03,1.1))
b.set_title("How the third dial lifts the zero",weight="bold",fontsize=12)
b.legend(loc="upper center",frameon=False,fontsize=8.4)
fig.savefig(ROOT/"darkcube.png",dpi=180)
