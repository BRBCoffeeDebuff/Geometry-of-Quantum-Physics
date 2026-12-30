"""51R. A fixed test for one clock and an independently calibrated margin."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4),layout="constrained")
rows=read("clocktest-grid")
for n,c in [(1024,gray),(4096,green),(16384,blue)]:
    z=[x for x in rows if int(x["cells"])==n]
    a.semilogx([int(x["cycles"]) for x in z],[100*float(x["floor"]) for x in z],"o-",color=c,label=f"{n:,} offsets")
a.axhline(8,color=orange,ls=":")
a.set(title="How the finite design loses precision",xlabel="Number of hidden cycles",ylabel="Error floor (%)",ylim=(-.4,11))
a.legend(frameon=False,fontsize=9)
rows=read("clocktest-power")
b.plot([100*float(x["error"]) for x in rows],[100*float(x["rejection"]) for x in rows],lw=2,color=blue)
for p in [4,8]:
    y=100*float(rows[10*p-1]["rejection"])
    b.plot(p,y,"o",color=orange)
    b.annotate(f"  {y:.2f}%",(p,y),va="bottom")
b.set(title="Reject at 14 mistakes or fewer in 300",xlabel="Underlying error (%)",ylabel="Rejection probability (%)")
fig.savefig(ROOT/"clocktest.png",dpi=180)
