"""50Z. Perfect thresholds and bunched count errors."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
for c,col,label in [(0,green,"Real plane"),(1,orange,"Single phase mode")]:
    z=[q for q in read("howmany-slots") if int(q["phase"])==c and q["case"]=="regular"]
    a.plot([int(q["m"]) for q in z],[int(q["k"]) for q in z],"o-",color=col,label=label)
    z=[q for q in read("howmany-data") if int(q["phase"])==c and int(q["m"])==3]
    b.plot([int(q["k"]) for q in z],[100*float(q["error"]) for q in z],"o-",color=col,label=label)
a.set(title="Photons needed with separate readings",xlabel="Distinct possible axes",ylabel="Smallest count for zero error")
a.legend(frameon=False)
b.set(title="One fixed mixer, three axes",xlabel="Photons in the same input mode",ylabel="Wrong sign (%)",yscale="log")
b.legend(frameon=False)
fig.savefig(ROOT/"howmany.png",dpi=180)
