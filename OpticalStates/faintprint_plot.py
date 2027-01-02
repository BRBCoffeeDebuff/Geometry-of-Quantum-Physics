import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import style,read,ROOT,green,gray,orange,blue
style(plt)
data=[r for r in read("faintprint-data") if r["code"]=="54Q"][:41]
q=read("faintprint-clock")
fig,(a,b)=plt.subplots(1,2,figsize=(11.65,4.3),layout="constrained")
for k,l,c in [("flag_given","Record switch disclosed",gray),("optimum","Best allowed",green),("fixed","Original reader",blue)]:
    a.plot([float(r["readability"]) for r in data],[float(r[k]) for r in data],color=c,label=l,lw=2)
a.set(xlabel="How well the surface distinguishes the alternatives",ylabel="Joint success probability",title="Better marks cost more",ylim=(.49,1.05))
a.legend(frameon=False,fontsize=9,loc="lower left")
for key,label,c in [("optimal","Best allowed",green),("fixed","Uncorrected sign",orange)]:
    b.plot([float(r["turn"]) for r in q],[float(r[key]) for r in q],label=label,color=c,lw=2,marker=".",ms=6)
b.set(xticks=[0,np.pi/2,np.pi,3*np.pi/2,2*np.pi],xticklabels=["0","π/2","π","3π/2","2π"],
      title="A clock hand can go past the mark",ylabel="Joint success probability",xlabel="Controlled rotation of the surface qubit",ylim=(.03,1.08))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"faintprint.png",dpi=180)
