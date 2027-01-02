"""50D. A single bit cannot cover one sixteenth at every angle."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,orange
style(plt)
fig,a=plt.subplots(figsize=(8.3,3.8),layout="constrained")
r=read("bitcut-data")[2:23]
a.plot(range(len(r)),[100*float(t["capacity"]) for t in r],lw=2.4,color=blue,label="One classical bit")
a.axhline(100/16,color=orange,ls="--",label="Needed at the optimum")
a.set(xlabel="Rotation of the aligned pair from the bit axis (degrees)",ylabel="Available fraction (%)",xlim=(0,20))
a.set_title("A perpendicular third dial limits what one bit can do",weight="bold",fontsize=12)
a.legend(frameon=False)
fig.savefig(ROOT/"bitcut.png",dpi=180)
