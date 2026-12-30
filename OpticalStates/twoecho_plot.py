"""46K. A bounded half-turn and the scale of finite errors."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,ink,blue,green,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.85))
t=np.linspace(0,np.pi,160)
a.plot(np.cos(t),np.sin(t),color=blue,lw=2.6)
a.plot([-1,1],[0,0],ls=":",color=gray)
for k,label in enumerate(["Empty","1/4","1/2","3/4","Full"]):
    x,y=np.cos(k*np.pi/4),np.sin(k*np.pi/4)
    a.scatter([x],[y],color=green if k in [0,4] else blue,s=63,zorder=4)
    a.text(x*1.12,y*1.14+(.025 if y>.3 else -.15),label,ha="center",weight="bold",fontsize=10)
a.scatter([0],[0],s=80,color=orange,zorder=4)
a.annotate("Dark return",xy=(0,0),xytext=(0,.37),color=orange,ha="center",weight="bold",
           arrowprops=dict(arrowstyle="->",color=orange))
a.text(0,-.43,"Only the two ends can balance at zero.",ha="center",color=gray)
a.set(xlim=(-1.36,1.36),ylim=(-.54,1.25),aspect="equal")
a.axis('off')
a.set_title("Energy fractions on a half turn",loc="left",weight="bold",fontsize=12,pad=13)
for model,lab,col in [('short','Incomplete deposit',blue),('rotate','Wrong input basis',green)]:
    rows=[r for r in read('twoecho-data') if r['model']==model]
    b.loglog([float(i['bad']) for i in rows],[float(i['exact_error']) for i in rows],
             lw=2.5,c=col,label=lab)
eps=np.geomspace(1.e-7,.01,121)
L=4*np.sqrt(eps)
b.loglog(eps,.5*(1-np.sqrt(1-eps-L**2))+L*np.sqrt(.25+np.pi**-2)+np.sqrt(eps)/2,
         c=orange,ls="--",label="Uniform upper bound")
b.set(xlabel="Allowed error probability on each return",ylabel="Worst error in mean energy fraction",
      xlim=(1.e-7,.01),ylim=(.0001,1))
b.set_title("Small return errors can hide larger shifts",weight="bold",loc="left",fontsize=12)
b.legend(frameon=False,fontsize=10,loc="upper left")
fig.tight_layout(pad=1.4,w_pad=2.2)
fig.savefig(ROOT/"twoecho.png",dpi=180)
