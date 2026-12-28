"""Figure assembled from the saved Fock and cutoff checks."""
import csv
from pathlib import Path
from matplotlib import pyplot as plt
from matplotlib.patches import Circle
import numpy as np

ROOT=Path(__file__).resolve().parent
def rows(name):
    with (ROOT/f"{name}.csv").open() as f:
        return list(csv.DictReader(f))

ink="#17324d"
deep="#187873"
amber="#b34823"
light="#dde8ec"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":"#93a9b0"})
fig,aa=plt.subplots(1,3,figsize=(14.4,5.1),gridspec_kw={"width_ratios":[1.05,1,1.03]})
fig.subplots_adjust(top=.72,bottom=.22,left=.037,right=.98,wspace=.29)
fig.text(.04,.91,"What can two separated regions tell us about particle exchange?",fontsize=19,weight="bold")
fig.text(.04,.835,"Free charged fields   /   Equal times   /   One radius equals one reduced Compton wavelength",fontsize=12)
for ax,title in zip(aa,["1   Choose two regions","2   Reverse the exchange rule","3   Check the numerical cutoff"]):
    ax.set_title(title,pad=15,fontsize=12.5,loc="left",weight="bold")
ax=aa[0]
ax.set_aspect("equal")
ax.set_xlim(-2.35,2.35)
ax.set_ylim(-1.60,1.79)
ax.axis("off")
for x,label,color in [(-1.125,"A",deep),(1.125,"B",amber)]:
    for r in np.linspace(1,.02,50):
        ax.add_patch(Circle((x,0),r,color=color,alpha=.07,lw=0))
    ax.add_patch(Circle((x,0),1,fill=False,edgecolor=color,lw=1.7))
    ax.text(x,0,label,ha="center",va="center",fontsize=20,weight="bold",color="white")
ax.annotate("",(-1.125,1.24),(1.125,1.24),arrowprops={"arrowstyle":"<->","color":ink})
ax.text(0,1.40,"2.25 radii",ha="center")
ax.text(0,-1.39,"No shared volume",ha="center",weight="bold")

ax=aa[1]
records=[r for r in rows("brackets") if r["mR"]=="1" and r["D_over_R"]=="2.25"
         and r["field"]!="mixed" and r["rule"]==("Fermi" if r["field"]=="scalar" else "Bose")]
z=[float(row["norm"])*1000 for row in records]
ax.bar([0,1],z,.57,color=[deep,amber])
for i,h in enumerate(z):
    ax.text(i,h+.12,f"{h:.3f}",ha="center",weight="bold")
ax.set(xticks=[0,1],xticklabels=["Fermi scalar","Bose spinor"],ylim=(0,4.5),
       ylabel="Vacuum commutator norm  ×  1,000")
ax.text(.95,.92,"Usual rules give zero",ha="right",transform=ax.transAxes,fontsize=10)
ax.spines["bottom"].set_linewidth(1.7)
ax=aa[2]
series=[r for r in rows("cutoff") if r["D_over_R"]=="2.25"]
x=[float(r["cutoff_pi"]) for r in series]
y=[float(r["dirac_fermi_norm"])*1000 for r in series]
ax.axhline(z[1],ls="--",lw=1.5,color=amber)
ax.loglog(x,y,"o-",color=ink,lw=2,ms=5)
ax.text(3.4,.20,"Fermi spinor with cutoff",fontsize=10.2)
ax.text(2.2,9,"Bose spinor reference",color=amber,fontsize=10.2)
ax.set(xlabel="Largest wave number  ×  radius / π",ylim=(1e-13,150),
       yticks=[1e-12,1e-9,1e-6,1e-3,1],xticks=[1,3,12,48,256],xticklabels=["1","3","12","48","256"])
ax.grid(axis="y",alpha=.22)
fig.text(.04,.044,"Middle and right use the same units. Removing short wavelengths spreads each region's influence beyond its boundary.",fontsize=11)
fig.savefig(ROOT/"sign.png",dpi=170)
