"""41P. An unobserved auxiliary space cannot remove the cost threshold."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ROOT,gray,green,orange,blue,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,4.6))
fig.subplots_adjust(left=.079,bottom=.19,top=.76,right=.967,wspace=.33)
fig.text(.025,.91,"Extra orbitals can stay out of sight",fontsize=19,weight="bold")
a.set_title("Mixing with four hidden orbitals",loc="left",pad=12,fontsize=13)
d=read("helpers-curve")
for k,c,label in [("three",blue,"Three observed particles"),("local",green,"Target probability")]:
    a.plot([float(x["mix"]) for x in d],[float(x[k]) for x in d],lw=2.5,c=c,label=label)
a.set(xlabel="Mixing probability per coupled pair",ylabel="Initial probability",xlim=(0,.5),ylim=(0,1.05))
a.legend(frameon=False,loc="upper right",fontsize=10)
b.set_title("A limit for any finite set of helpers*",loc="left",pad=12,fontsize=13)
d=read("helpers-time")
for k,c,ls,label in [("swap",green,"-","Direct exchange"),("pairwise_cap",orange,"--","Pairwise ceiling"),
                      ("shortcut",gray,":","Three-body shortcut")]:
    b.plot([float(x["cost"]) for x in d],[100*float(x[k]) for x in d],lw=2.5,c=c,ls=ls,label=label)
b.set(xlabel="Integrated spectral half-width / ℏ",ylabel="Local success (%)",
      xlim=(.68,.96),ylim=(96.9,100.2))
b.legend(frameon=False,loc="lower right",fontsize=10)
fig.text(.59,.026,"*Free global input and full energy budget",fontsize=9,color=gray)
fig.savefig(ROOT/"helpers.png",dpi=180)
