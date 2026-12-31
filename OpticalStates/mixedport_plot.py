import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange

style(plt)
D=read("mixedport-data")
fig,(a,b)=plt.subplots(1,2,figsize=(9.5,3.9),layout="constrained")
for ax,m,c in [(a,3,.5),(b,8,0.)]:
    z = [r for r in D if int(r["m"])==m and float(r["C"])==c]
    get=lambda k:[float(r[k]) for r in z]
    ax.plot(get("W"),get("lower"),color=blue,lw=2.2,label="Proved floor")
    ax.scatter(get("W")[::3],get("grid")[::3],s=21,color=orange,zorder=4,label="Finite search")
    if m==3:
        ax.plot(get("W"),[float(z[0]["D"])-2*w/3 for w in get("W")],
                color=green,ls="--",label="Aligned waves only")
    else:
        last=max(float(r["W"]) for r in z if r["realized"]=="1")
        ax.axvspan(last,max(get("W")),color=orange,alpha=.09,label="Beyond tested construction")
    ax.set_xlabel("Upper limit on unused probability")
    ax.grid(alpha=.15)
    ax.legend(frameon=False,fontsize=8.7,loc="upper right" if m==8 else "center right")
a.set_title("Three paths, half interference")
b.set_title("Eight paths, zero mean interference")
a.set_ylabel("Least squared movement")
fig.suptitle("How much must a report move the estimated shares?",fontsize=14)
fig.savefig(ROOT/"mixedport.png",dpi=155)
