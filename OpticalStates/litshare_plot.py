import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
q=read("litshare-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.45),layout="constrained")
for col,c,lab in [("mean_lit",green,"Direct calculation"),("lower",blue,"Guaranteed by counts")]:
    pts=[t for t in q if t["case"]=="blank" and 1e-8<float(t["fail"])<.011]
    a.plot([float(t["fail"]) for t in pts],[float(t[col]) for t in pts],"o-",ms=3,color=c,lw=2,label=lab)
a.set(xlabel="Probability of zero or multiple reports",ylabel="Mean fraction at the reporting lamp",xscale="log",title="At one quarter-turn per full amount")
a.legend(frameon=False,fontsize=9)
pts=[t for t in q if t["case"]=="steep"]
ss=np.linspace(1,2,300)
b.plot(ss,(1+2/ss)/3,color=blue,lw=2,label="Lower bound below two")
b.plot([float(t["speed"]) for t in pts],[float(t["mean_lit"]) for t in pts],"o",color=green,label="Largest share reports")
b.plot(2,0,"D",color=orange,label="An empty site reports",clip_on=False)
b.set(xlabel="Quarter-turns per full amount",ylabel="Fraction at the reporting lamp",title="With exactly one report every time",ylim=(0,1.05))
b.legend(frameon=False,fontsize=9,loc="center left")
fig.savefig(ROOT/"litshare.png",dpi=180)
