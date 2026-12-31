"""37V. Fraction of the signed pairing left after an instantaneous rotation."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
d=read("mixer-data")
p=read("mixer-prior")
fig,(a,b)=plt.subplots(1,2,figsize=(10.9,4.5),layout="constrained")
for j,col in enumerate([blue,orange]):
    r=d[3*j+1]
    h=float(r["uniform"])
    title=["One stage","Two stages"][j]
    a.barh(np.arange(3)+(.14 if j==0 else -.14),
           [float(d[3*j]["fixed"]),h,float(r["single"])],height=.26,color=col,label=title)
    vals=[u for u in p if int(u["stages"])==j+1 and float(u["spacing"])==.5]
    x=[int(u["tones"]) for u in vals]
    y=[float(u["optimum_mean"]) for u in vals]
    b.plot(x,y,"o-",color=col,label=title)
    b.axhline(h,color=col,ls=":",lw=2)
    b.text(230,h-.018,f"{h:.1%}",ha="right",va="center",color=col,fontsize=10)
a.set(yticks=[0,1,2],yticklabels=["Tuned 16×\naway","All tones","One known\ntone"],xlim=(0,1),xlabel="Fraction of reference phase")
a.legend(loc="lower right",frameon=False,fontsize=10)
a.set_title("Tuning helps over a narrow range",loc="left",pad=14)
b.set(xscale="log",xticks=[1,5,17,65,257],xticklabels=[1,5,17,65,257],
      ylim=(.59,.94),xlabel="Number of tones, equally spaced in log frequency",
      ylabel="Best mean fraction")
b.set_title("A wider test exposes the tradeoff",loc="left",pad=14)
fig.savefig(ROOT/"mixer.png",dpi=180)
