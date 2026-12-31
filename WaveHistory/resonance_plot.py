"""Forces, a circle of energies and the ambiguity of a quantized meter."""
from join import ROOT
import numpy as np
from matplotlib import pyplot as plt

ink,green,blue,orange,gray="#18374c","#007464","#385b95","#ba4b21","#536a7b"
plt.rcParams.update({"font.size":10.7,"axes.spines.top":False,"axes.spines.right":False,
 "text.color":ink,"xtick.color":ink,"ytick.color":ink,"axes.labelcolor":ink,"axes.edgecolor":ink})
def read(name):
    return np.genfromtxt(ROOT/("resonance-"+name+".csv"),names=True,delimiter=",",encoding="utf8",dtype=None)
fig=plt.figure(figsize=(14.7,6.6))
fig.text(.035,.914,"Can a push reveal a fixed energy step?",fontsize=21,weight="bold")
fig.text(.035,.830,"Choose one of three pushes at random. Plot the final energy on a dial that turns once for every proposed step.",fontsize=12,color=gray)
gs=fig.add_gridspec(1,3,left=.04,right=.967,wspace=.27,width_ratios=[1.06,1.08,1.31],top=.684,bottom=.23)
a,b,c=[fig.add_subplot(gs[i]) for i in range(3)]
a.set_title("One choice per launch",loc="left",weight="bold",pad=15)
b.set_title("Start at rest",loc="left",weight="bold",pad=15)
c.set_title("Average arrow length",loc="left",weight="bold",pad=15)
u=np.linspace(0,1,501)
f=np.sin(np.pi*u)**2*np.cos(4*np.pi*u)
for y,m,l in [(2.,1,"Forward     ¼"),(1.,0,"No push     ½"),(0.,-1,"Opposite    ¼")]:
    a.plot([0,1],[y,y],color="#cdd9e0",lw=1.)
    a.plot(u,y+m*.5*f,color=blue if m else green,lw=2.4)
    a.text(-.075,y,l,ha="right",va="center",fontsize=11)
a.set(xlim=(-.87,1.03),ylim=(-.55,2.65))
a.text(.5,-.86,"Time during the push",ha='center',fontsize=10.5)
a.axis('off')
b.set_aspect('equal')
b.plot(np.cos(u*np.pi*2),np.sin(u*np.pi*2),color='#9cb4c1',lw=1.8)
for x,y,color,lw in [(1.,0.,green,2.9),(0.,1.,blue,2.9),(.5,.5,orange,4.)]:
    b.annotate("",xy=(x,y),xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=color,lw=lw))
b.text(.00,1.09,"Either push",color=blue,ha='center')
b.text(1.02,-.17,"None",color=green,ha='center')
b.text(-1.18,-1.34,"Mean length  0.707",color=orange,weight='bold')
b.text(-.7,-.45,"¼ turn apart",color=gray,fontsize=10.)
b.set(xlim=(-1.35,1.35),ylim=(-1.4,1.35))
b.axis("off")
q=read("test")
j=[0,2,1,4,5]
values=q["measured"][j]
x=np.arange(5)[::-1]
c.barh(x,values,color=[green,blue,blue,orange,orange],height=.44)
for pos,title,y in zip(x,["Quantum levels","At rest","Random vibration","Rounded meter","Setting known early"],values):
    c.text(.005,pos+.32,title,fontsize=10.2)
    c.text(y+.018,pos,f"{y:.3f}",va="center",fontsize=9.5)
c.set(yticks=[],xlim=(0,1.09),ylim=(-.61,4.95),xlabel="Length after readout noise")
c.axvline(float(read("design")["cut"]),color=gray,lw=1.4,ls="--")
c.text(.80,2.12,"Decision\\nthreshold",ha="right",fontsize=9.6,color=gray)
c.spines['left'].set_visible(False)
fig.text(.035,.048,"12,000 simulated launches per mechanism. The two orange controls break different assumptions and mimic the quantum score.",fontsize=11,color=gray)
fig.savefig(ROOT/"resonance.png",dpi=160)
