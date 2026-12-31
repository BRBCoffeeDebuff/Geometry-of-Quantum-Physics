"""43K. Blank agreement and the clock outside the allowed controls."""
import matplotlib.pyplot as plt
from common import read, style, ROOT, blue, green, orange, gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.25,4.4),layout="constrained")
data=read("foldcopies-scan")
p=[r for r in data if r["map"]=="power"]
q=[r for r in data if r["map"]=="real"]
x=[float(r["strength"]) for r in p]
for ax, field, ref, title,yl in [(a,"blank","copies_blank","The same return","Blank probability"),
                                 (b,"folded_energy","copies_energy","Different energy costs","Mean energy in level spacings")]:
    ax.plot(x,[float(r[ref]) for r in p],color=blue, lw=3, label="Two copies")
    ax.plot(x,[float(r[field]) for r in p],color=orange,ls="--",lw=1.9,label="Twice around")
    ax.scatter(x[::3],[float(r[field]) for r in q[::3]], edgecolor=green,facecolor="white",
               s=36,zorder=3,label="Uneven analytic fold")
    ax.set(title=title,xlabel="Template strength",ylabel=yl)
    ax.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"foldcopies.png",dpi=180)
