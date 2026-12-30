"""50Y. Comparison by number of modes and number of questions."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.95),layout="constrained")
for c,color,label in [(0,green,"Real directions"),(1,orange,"Complex directions")]:
    z=[q for q in read("allaxes-data") if int(q["complex"])==c]
    a.plot([int(q["d"]) for q in z],[float(q["theory"]) for q in z],lw=2,color=color,label=label)
    a.axhline(float(z[0]["limit"]),color=color,ls=":")
a.set(xscale="log",xticks=[1,2,4,8,16,32,64,128],xticklabels=[1,2,4,8,16,32,64,128],
      title="All directions in the signal space",xlabel="Signal modes, plus one reference",ylabel="Guaranteed sign accuracy")
a.legend(frameon=False,fontsize=9)
z=read("allaxes-planar")
b.plot([int(q["m"]) for q in z],[float(q["formula"]) for q in z],"o-",color=blue,label="Equally spaced lines")
b.axhline(float(z[0]["circle"]),color=gray,ls="--",label="Every angle")
b.set(title="More questions in the same plane",xlabel="Number of lines",ylabel="Best sign accuracy",ylim=(.945,1.005))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"allaxes.png",dpi=180)
