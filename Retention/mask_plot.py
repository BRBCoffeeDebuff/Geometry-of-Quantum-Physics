"""One threshold counter, two attenuation procedures and sharp floors."""
from common import ROOT,read,style,blue,green,orange,gray,ink
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.95,6))
fig.subplots_adjust(left=.085,right=.962,top=.72,bottom=.225,wspace=.28)
fig.text(.038,.92,"Two ways to dim a pulse can reveal a hidden pair",weight="bold",size=16)
fig.text(.038,.84,"Block 80% of complete slots at random or remove 80% of the power from every slot. The detector efficiency is 80% in both cases.",color=gray)
controls=read("mask-controls")
x=np.arange(3)
for j,(key,name,c) in enumerate((("mask","Slot shutter",blue),("dim","Uniform attenuation",green))):
    t=np.array([float(controls[i][key]) for i in (2,1,0)])*100
    u=x+(j-.5)*.38
    a.bar(u,t,width=.36,color=c,label=name)
    for pos,y in zip(u,t):
        a.text(pos,y+1.6,f"{y:g}",ha="center",size=9.4,color=c)
a.set(xlim=(-.55,2.55),ylim=(0,100),xticks=x,xticklabels=["One photon","Two apart","Two together"],ylabel="Quiet launches (%)")
a.set_title("One bit per launch",weight="bold",loc="left",size=12,pad=15)
a.legend(loc="lower center",bbox_to_anchor=(.5,-.26),frameon=False,ncol=2,fontsize=9.1)
curves=read("mask-curve")
for d,c in ((4,blue),(8,orange)):
    r=[t for t in curves if int(t["d"])==d]
    x=[float(t["z"])*100 for t in r]
    y=[float(t["guarantee"])*100 for t in r]
    b.plot(x,y,lw=2.4,color=c,label=f"{d} slots")
    k=np.argmax(y)
    b.scatter(x[k],y[k],s=38,color=c)
b.set(xlim=(0,100),ylim=(0,7),xlabel="Fraction blocked on average (%)",ylabel="Minimum gap (percentage points)")
b.set_title("Smallest gap if a slot holds a pair",weight="bold",loc="left",size=12,pad=15)
b.legend(frameon=False,loc="upper left")
fig.text(.038,.047,"The gap on the right allows any number of extra photons. With many occupied slots a detector can click almost every time in both settings.",size=10,color=gray)
fig.savefig(ROOT/"mask.png",dpi=180)
