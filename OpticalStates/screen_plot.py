"""Two valid local curves can imply a negative joint event."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,green,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.85,5.2))
fig.subplots_adjust(left=.081,right=.961,top=.747,bottom=.203,wspace=.3)
fig.suptitle("A second port exposes an impossible probability",x=.028,y=.959,ha="left",weight="bold",fontsize=17)
t=np.linspace(0,6,501)
f=np.exp(-t)
p=f*(.5+.25*t-.005*t**2+.26*t**3/6)
q=f*(.5*t+.25*(1-t)**2-.005*t*(2-t)**2+.26*t**2*(3-t)**2/6)
for y,c,lab in [(p,blue,"Blank"),(q,green,"First mark"),(1-p-q,gray,"Other")]:
    a.plot(t,y,c=c,lw=2.3,label=lab)
a.set_title("A    All local responses look valid",loc="left",weight="bold",pad=12)
a.set(xlabel="Squared displacement",ylabel="Probability",ylim=(-.03,1.05),xlim=(0,6))
a.legend(frameon=False,fontsize=10)
r=[x for x in read("screen-jitter") if x["nodes"]=="moments40" and float(x["variance"])<=.02]
x=[float(u["variance"]) for u in r]
y=[float(u["probability"]) for u in r]
b.axhspan(-.0068,0,color=orange,alpha=.09)
b.axhline(0,c=gray,lw=1)
b.plot([0]+x,[-.005]+y,lw=2.2,c=blue,marker="o",ms=5)
b.set(xlabel="Added variance in the reference reading",ylabel="Predicted probability of two first marks",xlim=(-.0008,.021),ylim=(-.0068,.0085))
b.set_xticks([0,.005,.01,.015,.02])
b.set_title("B    Joint response after equal splitting",loc="left",weight="bold",pad=12)
b.text(.02,-.00545,"Impossible region",color=orange,ha="right",weight="bold",fontsize=10)
b.text(.0002,.0062,"Noise can hide the failure",color=blue,fontsize=10)
fig.text(.028,.038,"A constructed candidate for a wave reading. The negative prediction rules it out before any experiment is run.",fontsize=10,color=gray)
fig.savefig(ROOT/"screen.png",dpi=180)
