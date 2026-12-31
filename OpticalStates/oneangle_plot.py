"""A wave changes which way a single promotion must turn."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,ROOT,orange,green,blue,ink,gray
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.55))
fig.subplots_adjust(left=.081,bottom=.19,top=.76,right=.968,wspace=.33)
fig.text(.023,.91,"How far must one promotion turn?",fontsize=19,weight="bold")
d=read("oneangle-wave")
x=np.array([float(t["x"]) for t in d])
a.set_title("From the first shape to the third",loc="left",pad=13,fontsize=13)
for ax in (a,b):
    for k,c,ls,label in [("minimum",green,"-","Pairwise cost"),("ray",orange,"--","Nearest ray")]:
        y=np.rad2deg([float(t[k]) for t in d])
        ax.plot(x,y,c=c,ls=ls,lw=2.5,label=label)
    ax.set_xlabel("Weight of the third shape")
    ax.set_ylabel("Angle in degrees")
a.set(xlim=(0,1),ylim=(0,57))
a.scatter([.75],[36],color=ink,zorder=4)
a.annotate("36°",xy=(.75,36),xytext=(.75,24),ha="center",
           arrowprops=dict(arrowstyle="-",color=gray))
a.legend(loc="upper left",frameon=False)
b.set_title("Near the equal three-way split",loc="left",pad=13,fontsize=13)
b.set(xlim=(.92,1.003),ylim=(40,56),xticks=[.92,.94,.96,.98,1])
b.text(.958,52.3,"Pairwise cost",color=green)
b.text(.967,45.4,"Nearest ray",color=orange)
fig.savefig(ROOT/"oneangle.png",dpi=180)
