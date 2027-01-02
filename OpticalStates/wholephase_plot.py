"""The same half sine for two different physical questions."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray
style(plt)
q=read("wholephase-data")
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.7,4.8),layout="constrained",width_ratios=[1.15,1.2,.95])
u=np.arange(10)
A=np.diag(np.ones(7),1)
L=.5*np.eye(8)-(A+A.T)/4
cost,vec=np.linalg.eigh(L)
smooth=abs(vec[:,0])
smooth/=max(smooth)
H=np.eye(8)+(A+A.T)*float(q[6]["arrow"])
val,v=np.linalg.eigh(H)
s=v[:,0]/v[0,0]*smooth[0]
a.axhline(0,color=gray,lw=.8)
a.plot(u,np.r_[0,smooth,0],color=blue,marker="o",label="Smoothest pulse")
a.plot(u,np.r_[0,s,0],color=orange,marker="o",label="Phase bound")
a.set(xlabel="Position on an eight-point line",ylabel="Coefficient",xticks=[1,2,3,4,5,6,7,8],ylim=(-1.1,1.52))
a.set_title("One envelope, two uses",fontsize=12,weight="bold")
a.legend(frameon=False,ncol=1,fontsize=9,loc="upper right")
x=np.arange(1,13)
for k,label,col in [("unrestricted","Quantum optimum",blue),("arrow","All records fit arrows",orange)]:
    b.plot(x,[100*float(z[k]) for z in q[:12]],marker="o",color=col,label=label,ms=4)
b.axhline(50,color=green,ls="--",label="Measure, then prepare")
b.set(xlabel="Number of receivers",ylabel="Phase contrast (%)",ylim=(46,103),xticks=[1,2,3,4,6,8,10,12])
b.set_title("The cost of a shared description",fontsize=12,weight="bold")
b.legend(frameon=False,fontsize=9,loc="upper right")
names=["Measure first","All three fit","All pairs fit","Any channel"]
x=[.5,float(q[2]["arrow"]),.625,2/3]
for j,(label,y,col) in enumerate(zip(names,x,[green,orange,gray,blue])):
    c.barh(j,100*y,height=.5,color=col)
    c.text(100*y+1,j,f"{100*y:.2f}%",va="center",fontsize=10)
    c.text(2,j,label,va="center",color="white",fontsize=10,weight="bold")
c.set_title("Three receivers",fontsize=12,weight="bold")
c.set(xlabel="Phase contrast (%)",xlim=(0,86),yticks=[])
fig.savefig(ROOT/"wholephase.png",dpi=180)
