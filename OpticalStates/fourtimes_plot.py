"""42G. The missing four-time entries and a test that exposes them."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from common import style,read,ink,blue,orange,green,ROOT

style(plt)
fig,(ax,ay)=plt.subplots(1,2,figsize=(11.8,5.3),gridspec_kw={"width_ratios":[.86,1.35]})
fig.subplots_adjust(left=.055,right=.97,bottom=.18,top=.75,wspace=.26)
fig.text(.038,.91,"A single chamber can miss the difference between two orthogonal mixtures",
         fontsize=15.6,color=ink,weight="bold")
names=["12","13","14","23","24","34"]
M=np.fliplr(np.eye(6))
ax.imshow(M,cmap=ListedColormap(["#eaf0f5",blue]),interpolation="nearest")
for j in range(6):
    for k in range(6):
        ax.text(k,j,"?" if M[j,k] else "0",ha="center",va="center",color="white" if M[j,k] else "#6c8195",
                fontsize=13,weight="bold" if M[j,k] else "normal")
ax.set_xticks(range(6),names)
ax.set_yticks(range(6),names)
ax.set_xlabel("Pair of times")
ax.set_ylabel("Pair of times")
ax.set_title("Which differences can hide?",pad=14)
for edge in ax.spines.values():
    edge.set_visible(False)
data=read("fourtimes-data")
for key,title,c in [("split_plus","Mixture +",blue),("split_minus","Mixture −",orange),
                    ("same_plus","Matched arms, either mixture",green)]:
    ay.plot([float(v["time"]) for v in data],
            [float(v[key])*(50 if "same" in key else 100) for v in data],
            label=title,color=c,lw=2.35,ls="--" if key.startswith("same") else "-")
ay.set_ylabel("One stored in each arm (%)")
ay.set_xlabel("Right chamber stop time")
ay.set_ylim(0,1.62)
ay.set_xlim(-5,6)
ay.legend(frameon=False,fontsize=9.5,loc="upper right")
ay.set_title("Two separate chambers reveal a difference",pad=14,fontsize=12)
fig.savefig(ROOT/"fourtimes.png",dpi=180)
