"""45H. Brightness versus amplification of missed coincidences."""
import matplotlib.pyplot as plt
from common import read,style,gray,orange,green,blue,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.6))
rows=[q for q in read("manyshutters-data") if q["k"]=="2"]
n=[int(q["n"]) for q in rows]
for ax,key,c in [(a,"total",blue),(b,"coefficient",orange)]:
    y=[float(r[key]) for r in rows]
    ax.plot(n,y,lw=2.5,c=c)
    ax.set(xscale="log",xlabel="Number of target paths",xticks=[4,8,16,32,64,128,256,512,1024])
    ax.set_xticklabels([4,8,16,32,64,128,256,512,1024],fontsize=9)
    ax.grid(alpha=.15)
    ax.scatter(64,y[n.index(64)],c=green,zorder=4)
a.axhline(1,color=gray,lw=.8,ls="--")
a.text(56,.862,"93.94%",color=green)
b.text(86,1080,"× 2,016",color=green)
a.set(ylabel="Fraction reaching the two ports",ylim=(.17,1.08))
b.set(ylabel="Multiplier on mean pair error",yscale="log")
a.set_title("More paths leave more light for the target",loc="left",fontsize=12,weight="bold")
b.set_title("The same change amplifies small errors",loc="left",fontsize=12,weight="bold")
fig.tight_layout(pad=1.2,w_pad=1.7)
fig.savefig(ROOT/"manyshutters.png",dpi=180)
