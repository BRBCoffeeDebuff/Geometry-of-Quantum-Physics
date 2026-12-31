"""Show the consequence of a nondestructive vacancy check for timing."""
from common import ROOT,read,style,blue,orange,gray,ink,green
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.6,4.85))
fig.subplots_adjust(left=.065,right=.97,top=.735,bottom=.168,wspace=.26)
fig.text(.065,.9,"Checking for a vacancy changes the timing",weight="bold",size=17)
fig.text(.065,.824,"The same state before a binary check  •  both answers kept  •  two mean energy steps in either arm",color=gray)
m=np.arange(1.,34)
x=np.linspace(-2,2,801)
phase=np.exp(-2j*np.pi*np.outer(x/32,m))
f=np.r_[np.sqrt(31/33),np.full(32,np.sqrt(2/(32*33)))]
a.axvspan(-.5,.5,color="#ecf1f4")
a.plot(x,abs(phase@f)**2,lw=2.5,color=blue,label="Intact")
a.plot(x,abs(phase@(f/m))**2+abs(phase@(f-f/m))**2,color=orange,lw=2.5,label="Checked")
a.text(0,.35,"Gate",color=gray,ha="center")
a.set(xlim=(-2,2),ylim=(0,6),xlabel="Time from center in gate widths",ylabel="Relative density of singles")
a.legend(frameon=False,loc="upper left")
r=read("vacancy-data")
X=np.array([int(v["M"]) for v in r])
for name,label,c in (("ratio_intact","Intact",blue),("ratio_checked","Checked",orange),("reversed_ratio","Tail phase reversed",green)):
    y=[float(v[name]) for v in r]
    b.semilogx(X,y,".-",color=c,lw=2.2)
    b.text(2500,y[-1]+.17,label,color=c,ha="center",size=10)
b.axhline(3,color=gray,lw=1,ls="--")
b.text(4,3.13,"No-vacancy cap",color=gray,size=10)
b.set(ylim=(.5,4.8),xlabel="Inverse gate fraction",ylabel="In-gate singles / gate fraction")
fig.savefig(ROOT/"vacancy.png",dpi=180)
