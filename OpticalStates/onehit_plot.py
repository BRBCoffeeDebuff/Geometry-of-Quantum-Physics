"""38T. Compare entire input profiles and reveal the moving blind spot."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,ink,gray,ROOT

style(plt)
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.8),gridspec_kw={"width_ratios":[1.18,1]})
fig.subplots_adjust(top=.74,bottom=.21,wspace=.32,left=.075,right=.98)
fig.text(.04,.915,"How far can three pushes take a detector?",weight="bold",fontsize=18)
fig.text(.04,.845,"Probability of one positive momentum step on a freely moving rotor   •   calculated, no measurements",color=gray)
x=np.arange(6)
for j,(code,name,color) in enumerate([("square","Short",blue),("flat","Long",orange),("shaped","Long with phase change",green)]):
    rates=[float(v["plus"]) for v in read("onehit-compare") if v["profile"]==code]
    ax.bar(x+.26*(j-1),rates,width=.235,color=color,label=name)
ax.legend(loc="lower left",bbox_to_anchor=(-.045,1),frameon=False,ncol=3,
          columnspacing=.95,handlelength=.85,handletextpad=.4,fontsize=9)
ax.set(xticks=x,ylim=(0,1.035),xlabel="Input number",ylabel="Probability")
ax.text(4,.13,"Miss",color=ink,ha="center",weight="bold")
for j,M in enumerate([4,8,16]):
    rows=[r for r in read("onehit-data") if int(r["M"])==M and abs(float(r["g"])-M**-3)<1e-12]
    vals=[float(r["plus"]) for r in rows]
    bx.bar(np.arange(len(vals)),vals,width=.87,color=green,bottom=3.2-j*1.6)
    bx.plot([M],[3.2-j*1.6+.02],marker="x",ms=8,mew=2,color=orange)
    bx.text(17.4,3.2-j*1.6+(.65 if j<2 else 1.16),f"{M-1} pushes",ha="right",fontsize=10,
            color=gray,weight="bold",
            bbox=dict(facecolor="white",edgecolor="none",pad=1.5))
bx.set(yticks=[0,1,1.6,2.6,3.2,4.2],yticklabels=["0","1"]*3,
       ylim=(0,4.32),xticks=[0,1,4,8,12,16],xlabel="Input number",xlim=(-.5,17.7))
bx.set_title("The first missed input moves",pad=12,fontsize=12,weight="bold",color=ink)
fig.text(.04,.035,"Left   Same peak strength. The longer drive also works at two.     Right   More, weaker pushes take longer.  × marks a miss.",color=gray,fontsize=10)
fig.savefig(ROOT/"onehit.png",dpi=180)
