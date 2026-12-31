"""Show what two quiet fractions force and what they leave free."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, blue, orange, green, gray, ink
from pair import U, V

style(plt)
fig,(ax,bx) = plt.subplots(1,2,figsize=(11,4.7))
fig.subplots_adjust(bottom=.20,top=.82,wspace=.32,left=.085,right=.97)
fig.suptitle("Two silent readings constrain interference, even at unknown brightness",
             fontweight="bold",fontsize=15,y=.98)
rows = read("pair-data")
x = np.linspace(.47,.87,401)
top = (U*x-.25)/(-V)
ax.fill_between(x,0,x-x*x,color=gray,alpha=.085)
ax.fill_between(x,0,np.maximum(0,top-x*x),color=green,alpha=.23)
ax.plot(x,top-x*x,color=green,lw=1.6)
ax.plot(x,x*0,color=gray,lw=1.3)
ax.plot([.686786,.686786],[.037,.067376],lw=1,ls="--",color=ink)
for i,txt,dx,dy,color in [(1,"64",13,3,green),(4,"Same first reading",-103,10,orange),
                          (3,"0 or 128",7,2,blue)]:
    a,b = float(rows[i]["first_dark"]),float(rows[i]["both_dark"])
    b -= a*a
    ax.scatter(a,b,s=46,color=color,zorder=4)
    ax.annotate(txt,(a,b),xytext=(dx,dy),textcoords="offset points",color=color)
ax.text(.642,.025,"Forces >75% ↓",color=green,fontsize=10)
ax.set(title="A sufficient region in green",xlabel="First detector silent",ylabel="Both silent − (first silent)²",
       xlim=(.47,.87),ylim=(-.008,.11))
tail = [r for r in read("pair-tail") if r["target"]=="between" and r["admissible"]=="True"]
x = [float(r["mean"]) for r in tail]
y = [100*float(r["plus"]) for r in tail]
bx.set_xscale("log")
bx.scatter(64,100*float(rows[3]["plus"]),s=52,color=blue)
bx.text(76,74.62,"0 or 128 photons",color=blue)
bx.plot(x,y,"o-",color=orange,lw=1.4)
bx.axhline(100*float(tail[0]["infimum"]),color=green,ls="--")
bx.text(65,72.45,"Sharp floor   72.7923%",color=green)
bx.text(245,73.55,"Very bright pulses hidden\nin a mixture",color=orange)
bx.set(title="Same readings, different brightness",xlabel="Mean photon number (log scale)",
       ylabel="Actual plus outcomes (%)",ylim=(72.13,75.15),xlim=(52,5200))
fig.text(.5,.038,"Left   Shading uses the fixed linear test.     Right   All sources give 73.584% and 61.124% silence.",
         ha="center",color=gray,fontsize=10)
fig.savefig(ROOT/"pair.png",dpi=180)
