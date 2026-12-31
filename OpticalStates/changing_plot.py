"""44F. Equal means and unequal total distributions."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,ink,blue,orange,gray,green,ROOT
style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(10.9,4.45))
rows = read("changing-curve")
p,s1,s2,s3,m,u,r = (np.array([float(d[key]) for d in rows]) for key in rows[0])
a.stackplot(p,s1,s2,s3,colors=[blue,"#d7e7ee",green])
a.text(.83,.17,"Total 1",ha="center",color="white",weight="bold")
a.text(.36,.48,"Total 2",ha="center",color=ink,weight="bold")
a.text(.83,.80,"Total 3",ha="center",color="white",weight="bold")
a.set(xlim=(0,1),ylim=(0,1),xlabel="Splitter setting",ylabel="Probability")
a.set_title("The mean stays at two",loc="left",weight="bold",fontsize=12)
b.plot(p,m,lw=2.6,color=blue,label="Mean after compensation")
b.plot(p,u,lw=2.3,color=orange,ls="--",label="Mean without compensation")
b.plot(p,r,lw=2.6,color=green,label="Probability of a fractional total")
b.legend(frameon=False,fontsize=9,loc="center left")
b.set(xlim=(0,1),ylim=(0,2.65),xlabel="Splitter setting",ylabel="Mean total or probability")
b.set_title("A fractional reading can slip through",loc="left",weight="bold",fontsize=12)
b.grid(alpha=.15)
fig.tight_layout(w_pad=2)
fig.savefig(ROOT/"changing.png",dpi=180)
