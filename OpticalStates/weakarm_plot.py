import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,green,gray,orange,ROOT,read
style(plt)
q=[t for t in read("weakarm-data") if t["kind"]=="angle" and float(t["value"])>.7][5:]
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
for ax in (a,b):
    ax.set(xlabel="Weight on the third path",xscale="log",yscale="log")
x=[float(t["last"]) for t in q]
for k,c,l in [("reference_failure",green,"Reference"),("worst_failure",orange,"Worst alternative")]:
    a.plot(x,[float(t[k]) for t in q],".-",color=c,label=l)
a.set(ylabel="Probability of a count other than one",title="A faint third arm hides a bad device")
a.legend(frameon=False)
b.plot(x,[float(t["k"]) for t in q],".-",color=blue)
b.set(ylabel="Rigorous multiplier on reference error",title="Precision needed for a universal test")
fig.savefig(ROOT/"weakarm.png",dpi=180)
