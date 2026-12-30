"""52P. Distinguishing signed optical orders."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),layout="constrained")
rows=read("signedbit-data")
a.set_title("Every winding through twice-spin 16")
for r in rows:
    N,n=int(r["N"]),int(r["n"])
    if N>16:
        continue
    c={(2,2):green,(4,-4):orange}.get((N,n),blue)
    a.scatter(n,(1+float(r["score"]))*50,color=c,s=43 if c!=blue else 16,alpha=1 if c!=blue else .6)
a.set(xlabel="First path order",ylabel="Bright results (%)",ylim=(0,99))
a.annotate("target",(2,87.5),xytext=(5,89),color=green,arrowprops=dict(arrowstyle="->",color=green))
a.annotate("closest",(-4,78.125),xytext=(-14,86),color=orange,arrowprops=dict(arrowstyle="->",color=orange))
b.set_title("Upper bounds with calibration errors")
v=[max((1+float(r["upper"]))*50 for r in rows if int(r["N"])==N and (N,int(r["n"]))!=(2,2)) for N in range(50)]
b.bar(range(50),v,color=blue,width=.8,label="Other sectors")
b.bar(4,v[4],color=orange,width=.8)
b.hlines(50*(1+.312**.5),49.5,71,color=gray,ls="--",label="All remaining spins")
b.axhline(87.5,color=green,label="Ideal target")
b.set(xlabel="Twice the spin",xlim=(-2,70),ylim=(25,93))
b.legend(facecolor="white",framealpha=.97,loc="lower right",fontsize=10)
fig.savefig(ROOT/"signedbit.png",dpi=180)
