"""29V. Accuracy and motion of a fixed blank pointer at the terminal read."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,ink,blue,green,gray,orange
from speed import histogram
style(plt)
rows=[r for r in read("pointer-data") if r["case"]=="scan"]
fig,(a,b)=plt.subplots(1,2,figsize=(11.65,5.1),gridspec_kw={"width_ratios":[1.05,1]})
fig.subplots_adjust(left=.079,right=.965,wspace=.305,top=.695,bottom=.207)
fig.text(.032,.914,"Same returning wave, different records",fontsize=17,weight="bold")
fig.text(.032,.835,"Four possible arrival times. The pointer starts blank and reports on 60% of trials. Read once after four time units.",color=gray)
a.set_title("Where do the reports appear?",weight="bold",loc="left",pad=13,fontsize=12)
p=histogram(4,4)
x=np.arange(4)
b1=np.minimum(p,(.6-p[2])/2)
b1[0]=0
for pos,q,c,label in ((x-.185,b1,blue,"Least rotation"),(x+.185,[.15]*4,green,"No wrong reports")):
    a.bar(pos,p*100,width=.335,color="#dce4e9")
    a.bar(pos,np.array(q)*100,width=.335,color=c,label=label)
a.set_ylabel("Share of all launches (%)")
a.set_xticks(x,["Matched","1","2","3"])
a.set_xlabel("Fourier output",labelpad=6)
a.set_ylim(0,37)
a.legend(fontsize=9.6,frameon=False,ncol=1,loc="upper right",bbox_to_anchor=(1.02,1.065))
a.text(.182,6.4,"15",c="white",weight="bold",ha="center")
a.text(-.185,.55,"0",c=blue,weight="bold",ha="center")
b.set_title("How much more must the device turn?",weight="bold",loc="left",pad=13,fontsize=12)
xx=np.array([float(r["extra"]) for r in rows])
yy=np.array([100*float(r["correct"])/.6 for r in rows])
b.plot(xx,yy,lw=2.7,color=ink)
b.scatter(xx[[0,-1]],yy[[0,-1]],c=[blue,green],s=48,zorder=3)
b.set_xlim(-.008,.181)
b.set_ylim(72.5,103)
b.set_xticks(np.arange(0,.19,.04))
b.set_yticks(range(75,101,5))
b.grid(axis="y",alpha=.14)
b.set_ylabel("Best accuracy among reports (%)")
b.set_xlabel("Extra rotation (radians)",labelpad=6)
b.text(.009,74.52,"74.96%",color=blue,weight="bold")
b.annotate("100% at 0.166 rad",xy=(xx[-1],99.6),xytext=(.083,85.5),weight="bold",color=green,
           arrowprops=dict(arrowstyle="->",color=green))
fig.text(.033,.031,"Colored portions include a time report. Gray portions are undecided. Each pair of bars has the same total height.",fontsize=10,color=gray)
fig.savefig(ROOT/"pointer.png",dpi=180)
