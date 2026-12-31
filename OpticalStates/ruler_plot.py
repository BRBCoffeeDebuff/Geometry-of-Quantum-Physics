"""How a noisy reference selects a stretched vacuum and how the test can fail."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, ink, gray, orange, blue, green

style(plt)
fig,ax=plt.subplots(1,3,figsize=(13,4.95))
fig.subplots_adjust(left=.067,right=.974,bottom=.22,top=.73,wspace=.37)
fig.text(.031,.915,"How often can a pulse stay quiet against a moving reference?",fontsize=18,weight="bold")
fig.text(.032,.834,"One measured bit per launch    /    Gaussian shifts in one wave component    /    target amplitude gain 2    /    36S",fontsize=11,color=gray)
a=ax[0]
t=[r for r in read("ruler-curve") if r["tag"]=="target"]
a.semilogx([float(r["input_gain"]) for r in t],[float(r["rate"]) for r in t],color=blue,lw=2.4)
a.axhline(float(t[0]["classical"]),color=orange,ls="--")
a.scatter([2],[.4],color=blue,zorder=5)
a.set_xticks([.25,.5,1,2,4],["¼","½","1","2","4"])
a.set(xlabel="Gain of a pure stretch",ylabel="Quiet probability",ylim=(.1,.434))
a.text(.27,.355,"Ordinary wave limit",color=orange,fontsize=10)
a.set_title("A   The winning pulse",loc="left",weight="bold",pad=10)
a=ax[1]
row=read("ruler-data")[0]
x=np.arange(2)
for j,(cols,col,label) in enumerate([(("maximum","discrete_target"),blue,"Stretched vacuum"),
                                    (("continuous_cat","discrete_cat"),green,"Even superposition")]):
    a.bar(x+(j-.5)*.35,[float(row[k]) for k in cols],width=.35,color=col,label=label)
a.set_xticks(x,["Gaussian","Two fixed shifts"])
a.set(xlabel="Shift law at the same variance",ylabel="Quiet probability",ylim=(0,.72))
a.legend(frameon=False,fontsize=10)
a.set_title("B   A failed shortcut",loc="left",weight="bold",pad=10)
a=ax[2]
rows=read("ruler-shared")
for key,col,name in [("shared",orange,"Shared sign"),("independent",blue,"Independent signs")]:
    a.plot([float(r["alpha_before_stretch"]) for r in rows],[float(r[key]) for r in rows],
           "o-",lw=2,color=col,label=name)
a.set(xlabel="Offset before stretching",ylabel="Quiet probability after mixing",ylim=(.17,.43))
a.legend(frameon=False,loc=(.36,.50),fontsize=10)
a.set_title("C   A hidden instruction",loc="left",weight="bold",pad=10)
fig.text(.032,.046,"A and B test one pulse. C tests the difference between two pulses. A shared random offset disappears even when each pulse is strongly mixed.",fontsize=10,color=gray)
fig.savefig(ROOT/"ruler.png",dpi=180)
