"""42J. The sign is missing from each interval and present in the union."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,style,read,ink,orange,blue,green

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12,5))
fig.subplots_adjust(left=.085,right=.97,bottom=.18,top=.75,wspace=.28)
fig.text(.04,.91,"A comparison across two windows can reveal a sign",fontsize=17,weight="bold",color=ink)
for shift,c,lab in [(0.,blue,"Same signs"),(-3.,orange,"Opposite signs")]:
    a.hlines(shift,-1.65,5.65,color=ink,alpha=.25)
    a.text(2.,shift+.35,lab,ha="center",color=c,fontsize=10)
    for mid,v in [(0.,1.),(4.,1. if not shift else -1.)]:
        a.plot(np.array([-1,-1,1,1])+mid,shift+np.array([0,v,v,0]),color=c,lw=2.3)
for m in [0.,4.]:
    a.axvspan(m-1,m+1,color=green,alpha=.1)
a.set_xlabel("Time in units of one half-window")
a.set_ylabel("Field in the two preparations")
a.set_yticks([-4,-3,-2,-1,0,1],["−1","0","+1","−1","0","+1"])
a.set_xlim(-1.65,5.65)
a.set_ylim(-4.4,1.4)
a.set_title("Every connected interval gives the same score",pad=14,fontsize=11)
r=read("twowindows-data")
D=np.array([float(t["D"]) for t in r])
s=[float(t["gap"]) for t in r]
b.loglog(D,64*np.pi/(15*D**2),color=blue,label="Large separation prediction",lw=1.9)
b.loglog(D,s,ls="none",marker="o",ms=7,color=orange,mfc="white",mew=1.7,label="Covariance calculation")
b.set_xticks([3,6,10,20,40,80],["3","6","10","20","40","80"])
b.minorticks_off()
b.legend(loc="upper right",frameon=False,fontsize=9)
b.set_xlabel("Distance between window centers")
b.set_ylabel("Difference in relative entropy (nats)")
b.set_title("The joint score separates the two preparations",pad=14,fontsize=11)
fig.savefig(ROOT/"twowindows.png",dpi=180)
