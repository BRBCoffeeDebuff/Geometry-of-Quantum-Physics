"""A silent group at one resolution and incompatible finer records."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, blue, orange, green, gray, ink

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.55))
fig.subplots_adjust(bottom=.205,top=.815,wspace=.31,left=.09,right=.971)
fig.suptitle("A fractional power fits two detectors and fails at three",
             y=.975,fontsize=16,fontweight="bold")
x=np.linspace(0,.5,401)
gap=100*((1-x)**1.5-x**1.5-1+2*x)
ax.fill_between(x,0,gap,color=orange,alpha=.09)
ax.plot(x,gap,color=orange,lw=2.5)
data=read("divide-test")[0]
a=float(data["weak"])
b=100*(float(data["alternative"])-float(data["limit"]))
ax.scatter(a,b,s=55,color=orange)
ax.plot([a,a],[0,b],color=gray,ls=":")
ax.text(.225,2.66,"2.619 points",color=orange,fontweight="bold")
ax.text(.201,.29,"18.57% share",color=ink)
ax.axhline(0,color=ink,lw=1)
ax.set(title="Excess over the integer bound",xlim=(0,.50),ylim=(-.08,3.12),
       xlabel="Fraction sent to the weaker detector",ylabel="Signed excess (percentage points)")
x=np.linspace(0,1,1001)
row=read("divide-uniform")[-1]
lam=float(row["fit"])
y=100*(lam*x+(1-lam)*x*x-x**1.5)
bx.axhline(0,color=gray,lw=.8)
bx.plot(x,y,lw=2.4,color=blue)
for side,s in (("small",1),("large",-1)):
    a=float(row[side])
    b=100*float(row["uniform_error"])*s
    bx.axhline(b,ls=":",color=gray)
    bx.scatter(a,b,s=50,color=blue,zorder=4)
bx.text(.31,1.05,"+1.409",color=blue)
bx.text(.33,-1.18,"−1.409",color=blue)
bx.set(title="Closest count mixture across all fractions",xlim=(0,1),ylim=(-1.75,1.75),
       xlabel="Fraction allowed to contain every report",ylabel="Quiet-rate error (percentage points)")
fig.text(.5,.038,"Left   Strong alone minus weak alone.      Right   Best common fit uses 38.93% singles and 61.07% pairs.",
         ha="center",color=gray,fontsize=10)
fig.savefig(ROOT/"divide.png",dpi=180)
