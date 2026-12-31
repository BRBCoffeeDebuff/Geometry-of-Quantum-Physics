"""38Y. One hidden conductor produces the optimal quadratic cost."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ink,ROOT

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.8,5.25),gridspec_kw={'width_ratios':[1.13,1]})
fig.subplots_adjust(top=.735,bottom=.21,left=.03,right=.974,wspace=.23)
fig.text(.032,.914,"One common conductor changes what the rings can store",fontsize=17.8,weight="bold")
fig.text(.032,.836,"An equal capacitor from each receiver to the center, and one more to ground, gives the largest normalized energy gap.",color=gray)
def cap(x,y,Y):
    c=(y+Y)/2
    for d in [-1,1]:
        z=c+d*.048
        ax.plot([x-.14,x+.14],[z,z],color=ink,lw=2.6)
        ax.plot([x,x],[z,c+d*abs(Y-y)/2],color=gray,lw=1.8,zorder=-1)
for i,x in enumerate([-1.2,0.,1.2]):
    cap(x,1.55,.52)
    ax.scatter(x,1.55,s=620,color=blue,zorder=3)
    ax.text(x,1.55,str(i+1),color="white",ha="center",va="center",weight="bold",zorder=4)
    ax.text(x+.20,1.03,"C",ha="left",va="center",color=blue)
ax.plot([-1.2,1.2],[.52,.52],lw=3,color=green)
ax.scatter(0,.52,color=green,s=120,zorder=4)
ax.text(-.23,.28,"No net charge",color=green,ha="right",fontsize=10)
cap(0,.52,-.51)
ax.text(.2,0,"C",color=blue,va='center')
for i in range(3):
    ax.plot([-.16+.05*i,.16-.05*i],[-.51-i*.065]*2,color=ink,lw=2)
ax.text(.26,-.58,"Ground",va="center",color=gray)
ax.set(xlim=(-1.7,1.7),ylim=(-.78,1.96),aspect="equal")
ax.axis('off')
ax.set_title("A passive three-receiver network",color=ink,weight="bold",fontsize=12)
z=np.linspace(.001,.999,301)
bx.fill_between(z,z**2,1,color=green,alpha=.09)
bx.plot(z,z**2,color=green,lw=2.4)
r=read("network-control")
from fractions import Fraction
a,b=[float(Fraction(v["G12"])) for v in r[:2]]
bx.plot([2/3]*2,[a,b],color=orange,ls="--",lw=2)
bx.scatter([2/3]*2,[a,b],color=[orange,green],s=56,zorder=3)
bx.annotate("Passive limit  4/9",xy=(2/3,b),xytext=(.11,.61),arrowprops=dict(arrowstyle="->",color=green),color=green,weight='bold')
bx.annotate("Extra tie  1/3",xy=(2/3,a),xytext=(.59,.13),arrowprops=dict(arrowstyle="->",color=orange),color=orange,weight='bold')
bx.set(xlim=(0,1),ylim=(0,1.02),xlabel="Matched coefficients  G₁₃ = G₂₃",ylabel="Third coefficient  G₁₂")
bx.set_title("Positive capacitors require G₁₂ ≥ G₁₃ G₂₃",color=ink,weight="bold",fontsize=12,pad=14)
fig.text(.037,.038,"Right   All isolated step energies are one. Points below the curve would require a different physical model.",color=gray,fontsize=10.5)
fig.savefig(ROOT/"network.png",dpi=180)
