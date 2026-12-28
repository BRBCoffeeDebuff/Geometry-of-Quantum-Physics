"""28H. Same counts, same fringes, and a range of joint scores."""
import csv
from matplotlib import pyplot as plt
import numpy as np
from check import ROOT
ink,blue,orange,gray,green="#12394c","#355f99","#b74416","#546d7a","#067363"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
def read(s):
    with (ROOT/("boundary-"+s+".csv")).open() as f:
        return list(csv.DictReader(f))
rows=read("range")
fig=plt.figure(figsize=(13.4,6.15))
fig.text(.067,.90,"When the boundary forgets which labels moved",fontsize=20,weight="bold")
fig.text(.067,.82,"The same counts and pairwise interference allow an interval of joint scores. One extra label comparison can fix the answer.",fontsize=11.8,color=gray)
gs=fig.add_gridspec(1,2,left=.078,right=.967,wspace=.38,top=.68,bottom=.238)
a,b=[fig.add_subplot(gs[i]) for i in range(2)]
a.set_title("Same records as the chosen pulses",loc="left",fontsize=13,pad=14,weight="bold")
b.set_title("When the two early weights match",loc="left",fontsize=13,pad=14,weight="bold")
x,y=np.array([[float(r["swap12"]),float(r["score"])] for r in rows]).T
a.axhline(0,color=ink,lw=1)
a.plot(x,y,color=blue,lw=2.5)
a.scatter([x[0],x[-1]],[y[0],y[-1]],s=65,color=[green,orange],zorder=5)
a.text(.006,.128,"Original   +0.137",color=green,weight="bold")
a.text(.057,-.32,"Alternative   −0.312",color=orange,weight="bold")
a.set(xlabel="Antisymmetric probability on the first pair",ylabel="Joint score",
      xlim=(-.007,.18),ylim=(-.364,.19),xticks=[0,.04,.08,.12,.16])
data=read("scan")[:-1]
r,p,w=np.array([[float(u[k]) for k in ("ratio","max_pair_difference","difference_joint")] for u in data]).T
b.plot(np.r_[1.,r],np.r_[1/np.sqrt(3),w],lw=2.5,color=orange,label="Gap between joint scores")
b.plot(np.r_[1.,r],np.r_[0.,p],lw=2.5,color=green,label="Largest change in any pair entry")
b.scatter([1.,1.],[1/np.sqrt(3),0.],s=56,color=[orange,green],zorder=4)
b.set(xlabel="Early amplitude ratio",ylabel="Change upon recording the last time",
      ylim=(-.042,.66),xlim=(.97,2),xticks=[1.,1.25,1.5,1.75,2.])
b.legend(frameon=False,loc="center left",fontsize=10.3)
for ax in (a,b):
    ax.grid(axis="y",color="#d1dfe6",alpha=.55)
    ax.set_axisbelow(True)
fig.text(.067,.064,"Left   One constructed family attains the full range.      Right   A different family hides a finite score difference even from every pair at ratio one.",color=gray,fontsize=10.)
fig.savefig(ROOT/"boundary.png",dpi=155,facecolor="white")
