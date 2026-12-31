"""How unequal attenuation reveals destination and phase errors."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,read,gray,green,blue,orange
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.1))
fig.subplots_adjust(left=.09,right=.975,top=.725,bottom=.22,wspace=.33)
fig.text(.051,.91,"A correct total can hide the wrong port",size=18,weight="bold")
fig.text(.051,.835,"Left   •   All three meters report one unit.         Right   •   The calibration must resolve increasingly small differences.",size=11)
x=np.linspace(0,2*np.pi,361)
def first(theta):
    return (np.sqrt(.7)*np.cos(theta)+np.sqrt(.3)*np.sin(theta)*np.exp(1j*x))
for theta,label,col in [(0,"Correct",green),(np.pi/2,"Swapped",orange),(.1,"Rotated by 0.1 rad",blue)]:
    a.plot(x/np.pi,100*abs(first(theta))**2,label=label,color=col,lw=2)
rows=read("ports-sector")
for r in rows:
    if float(r["angle"])==.1:
        a.scatter(float(r["phase"])/np.pi,100*float(r["first"]),s=26,color=blue)
a.set_ylim(22,87)
a.set_ylabel("Reports naming the first port (%)")
a.set_xticks([0,.5,1,1.5,2],["0","π/2","π","3π/2","2π"])
a.set_xlabel("Relative phase of a 70/30 input")
a.legend(frameon=False,loc="center",ncol=2,fontsize=10)
a.set_title("One input excitation",loc="left",fontsize=12)
rows=read("ports-tail")
for t2,col,lab in [(.375,blue,"½ and ⅜"),(1/3,green,"½ and ⅓")]:
    d=[r for r in rows if abs(float(r["t2"])-t2)<1e-10]
    b.semilogy([int(r["limit"]) for r in d],[float(r["inside_gap"]) for r in d],"-o",color=col,label=lab)
b.legend(frameon=False,loc="upper right",title="Power fractions",fontsize=10)
b.set_xticks([1,3,5,8,12,16,20])
b.grid(axis="y",alpha=.2)
b.set_xlabel("Largest total occupation included")
b.set_ylabel("Smallest gap between scores")
b.set_title("Two ports with unequal filters",loc="left",fontsize=12)
fig.text(.051,.041,"A common filter cannot detect the swap. With power fractions ½ and ¼, two units on the first port exactly mimic one on the second.",color=gray,size=10)
fig.savefig(ROOT/"ports.png",dpi=180)
