"""38D. A measured contrast and the sensitivity to the shape inside the gate."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.65),layout="constrained")
d=read("filters-data")[:91]
x,y,z=[np.array([float(r[k]) for r in d]) for k in ("phase_degrees","blank","whole_mode")]
a.plot(x,y*100,c=blue,lw=2.6)
a.plot(x,z*100,c=gray,lw=2,ls="--")
a.scatter(x[::45],100*y[::45],c=blue,zorder=3)
for j in (0,45,90):
    a.annotate(f"{100*y[j]:.1f}%",(x[j],100*y[j]),xytext=(0,9),ha="center",
               textcoords="offset points",color=blue,fontsize=10)
a.text(7,49,"Two chosen shapes",color=blue)
a.text(24,27.5,"Whole-mode counter",color=gray)
a.set(xlim=(-7,97),ylim=(25,58),ylabel="Blank probability (%)",xlabel="Phase turn (degrees)",
      xticks=[0,15,30,45,60,75,90])
a.set_title("One pulse at three phases",loc="left",pad=13)
d=read("filters-window")
x,y=[np.array([float(r[k]) for r in d]) for k in ("carrier","minimum_nonblank")]
b.semilogy(x,y,color=orange,lw=2.6)
b.set(xlim=(0,5),ylim=(1e-10,1),xlabel="Oscillation rate on the logit time coordinate",
      ylabel="Minimum response probability on vacuum")
b.scatter(x[::40],y[::40],color=orange)
b.text(.17,1e-5,"Same duration\nFaster oscillations\nBest second shape",color=gray)
b.grid(axis="y",alpha=.18)
b.set_title("Window length alone sets no floor",loc="left",pad=13)
fig.savefig(ROOT/"filters.png",dpi=180)
