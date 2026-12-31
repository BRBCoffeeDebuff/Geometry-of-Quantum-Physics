"""45C. A full circle of mergers can hide the wrong dependence on input size."""
import matplotlib.pyplot as plt
from common import style,read,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.45))
data=read("twosizes-data")
for tag,col,k,lab,ls in [("plain",blue,"one","Ordinary, one or two","-"),
                          ("fifth",green,"one","Five turns, one","-"),
                          ("fifth",orange,"two","Five turns, two halves","--")]:
    s=[r for r in data if r["case"]==tag]
    a.plot([float(q["ratio"]) for q in s],[float(q[k]) for q in s],c=col,lw=2,ls=ls,label=lab)
a.axvline(1.,color=gray,ls=":",lw=1.1)
a.axhline(0,color=gray,lw=.8)
a.set(xlabel="Total aligned strength in units of R",ylabel="Interaction with the reference",ylim=(-.16,.4),xlim=(0,2))
a.legend(loc="upper left",fontsize=9,frameon=False)
a.set_title("One arrow versus two aligned halves",weight="bold",fontsize=12,loc="left")
sel=read("twosizes-exact")[:21]
b.bar([int(r["k"]) for r in sel],[float(r["gain"]) for r in sel],color=[blue if r["k"]=="4" else green for r in sel])
b.axhline(2,color=orange,lw=1.4,ls="--",label="Floor outside one turn")
b.set(xticks=[0,1,4,8,12,16,20],xlabel="Oscillations per turn",ylabel="RMS error multiplier",ylim=(0,4.2))
b.set_title("The combined check detects extra turns",weight="bold",fontsize=12,loc="left")
b.legend(loc="upper right",fontsize=9,frameon=False)
for ax in (a,b):ax.grid(axis="y",alpha=.14)
fig.tight_layout(pad=1.2,w_pad=1.6)
fig.savefig(ROOT/"twosizes.png",dpi=180)
