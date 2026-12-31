import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
q=read("hiddenmodes-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.3),layout="constrained")
for rule,c,l in [("bypass",orange,"No mixing"),("common",blue,"One common rotation"),("separate",green,"Separate local rotations")]:
    s=[t for t in q if t["rule"]==rule]
    a.plot([int(t["n"]) for t in s],[float(t["single"]) for t in s],"o-",color=c,label=l)
a.set(xlabel="Total photons, one in the visible polarization",ylabel="Probability of one report",title="Can extra photons stay invisible?",ylim=(0,1.08))
a.legend(frameon=False,fontsize=9,loc="lower left")
x=np.arange(3)
bot=np.zeros(3)
for key,c,l in [("none",gray,"Silent"),("single",blue,"One report"),("double",orange,"Two reports")]:
    y=np.array([float(t[key]) for t in q if t["n"]=="2"])
    b.bar(x,y,bottom=bot,label=l,color=c,width=.6)
    bot+=y
b.set(xticks=x,xticklabels=["No mixing","Common","Separate"],ylabel="Probability",title="Two photons, one per polarization",ylim=(0,1.18))
b.legend(ncol=3,frameon=False,fontsize=9,loc="upper center")
fig.savefig(ROOT/"hiddenmodes.png",dpi=180)
