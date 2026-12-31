"""31X. A gap in possible survival rates and a failure at finite resolution."""
from common import ROOT,read,style,blue,green,orange,gray,ink
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,6.2))
fig.subplots_adjust(left=.085,right=.965,top=.715,bottom=.235,wspace=.265)
fig.text(.036,.92,"What can a quiet interval tell us about the number of marks?",size=15.5,weight="bold")
fig.text(.036,.84,"The first half can be empty equally often for two very different records. A shorter quiet interval separates this pair of models.",color=gray)
r=read("void-data")
for key,lab,c,ls in (("dyadic","Two correlated times",blue,"-"),("three","Three independent times",orange,"--")):
    z=[i for i in r if i["model"]==key]
    x=np.array([float(i["t"]) for i in z])
    f=np.array([float(i["inside"]) for i in z])
    a.plot(100*(1-x),100*f,lw=2.3,color=c,label=lab,ls=ls)
    a.scatter([25,50],100*f[[300,200]],s=37,color=c,zorder=4)
a.set(xlim=(0,100),ylim=(-1,102),xticks=[0,25,50,75,100],xlabel="Length of quiet interval (% of packet)",ylabel="Chance that the interval is empty (%)")
a.text(52,15,"Both 12.5%",color=ink,size=10)
a.text(28,52,"51.56%",color=blue,size=10)
a.text(5,35,"42.19%",color=orange,size=10)
a.legend(loc="upper right",frameon=False,fontsize=9.4)
a.set_title("Same silence through half the packet",loc="left",size=12,pad=13,weight="bold")
x=np.linspace(0.,1.,500)
for j,w in enumerate((1/4,1/8,1/16)):
    b.plot(x*50,100*np.maximum(0.,1-x/2/w),lw=2.3,color=[gray,blue,green][j],label="Window of 1/"+str(int(1/w)))
b.set(xlim=(0,30),ylim=(-1,102),xlabel="Separation of two marks (% of packet)",ylabel="Expected score for one time (%)")
b.legend(loc="upper right",frameon=False,fontsize=9.6)
b.set_title("Two close marks can look like one",loc="left",size=12,pad=13,weight="bold")
b.text(13.7,45,"Shorter windows\nseparate closer marks",size=10,color=ink)
fig.text(.036,.09,"Left curves use a uniformly chosen starting time. Each model repeats its own quiet-interval probabilities after a silent first half.",color=gray,size=10)
fig.text(.036,.045,"Right curves show the response of a finite test to a pair of marks. At zero separation every window sees just one occupied time.",color=gray,size=10)
fig.savefig(ROOT/"void.png",dpi=180)
