import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,orange,green,gray,ROOT,read

style(plt)
rows=read("clockreader-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.2),layout="constrained")
eight=[t for t in rows if t["L"]=="8"]
for key,c,lab in [("optimal",green,"Optimal"),("sine",blue,"Sine"),("uniform",orange,"Uniform")]:
    a.plot([1+int(t["M"]) for t in eight],[1-float(t[key]) for t in eight],".-",label=lab,color=c)
a.set(xscale="log",yscale="log",xlabel="Available clock levels",ylabel="One minus Bell overlap",title="Reading the eight-level source")
a.legend(frameon=False)
states=[t for t in read("clockreader-states") if t["L"]=="8" and t["M"]=="16"]
for key,c,l in [("amplitude",green,"Tuned to both gaps"),("sine",blue,"Tuned to one step")]:
    b.plot([int(t["j"]) for t in states],[float(t[key]) for t in states],"o-",color=c,label=l)
b.set(xlabel="Clock level",ylabel="Amplitude",title="A clock with 17 levels",ylim=(0,.402))
b.legend(loc="lower center",frameon=False,fontsize=10)
fig.savefig(ROOT/"clockreader.png",dpi=180)
