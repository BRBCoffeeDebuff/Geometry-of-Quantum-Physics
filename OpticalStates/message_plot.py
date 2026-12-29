"""39O. Cover the projected responses and check the unresolved loss."""
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse,Circle
from common import read,style,ROOT,blue,green,gray,orange
style(plt)
fig,(a,b)=plt.subplots(2,1,figsize=(11.6,7.55),gridspec_kw={"height_ratios":[1.16,1]})
fig.subplots_adjust(top=.805,bottom=.165,left=.106,right=.95,hspace=.53)
fig.text(.047,.922,"Five bits can choose a return pulse",fontsize=20,weight="bold")
fig.text(.047,.866,"Two weighted readings locate a point inside the ellipse. Send the index of the nearest of 32 prepared replies.",color=gray)
a.add_patch(Ellipse((0,0),194,30.5,fc=blue,ec=blue,alpha=.12))
a.add_patch(Ellipse((0,0),194,30.5,fill=False,ec=blue,lw=1.5))
for r in read("message-book"):
    if r["layout"]!="graded":
        continue
    x,y=float(r["x"])/1000,float(r["y"])/1000
    a.add_patch(Circle((x,y),10,fc="none",ec=green,lw=1,alpha=.63))
    a.scatter(x,y,color=green,s=23)
a.set(xlim=(-106,106),ylim=(-21,21),xticks=range(-100,101,20),yticks=[-15,0,15],
      ylabel="Second reading",xlabel="First reading   ·   both scales in thousandths",aspect="equal")
for k,c,lab in [("uniform",orange,"Equal widths"),("graded",green,"Varying widths")]:
    rows=[r for r in read("message-grid") if r["layout"]==k]
    b.plot(range(1,9),[1e6*float(r["total"]) for r in rows],"o-",lw=2.2,color=c,label=lab)
b.axhline(100,ls="--",color=gray,lw=1.3)
b.text(8.13,105,"Goal",va="center",color=gray,fontsize=10)
b.legend(frameon=False,loc="lower left")
b.set(xlim=(.7,8.6),ylim=(49,110),xticks=range(1,9),xlabel="Strip number, moving from the middle toward either tip",ylabel="Excess cost bound\n(millionths)")
fig.text(.047,.045,"Circles show the whole error allowance in the plane. The bounds below the drawing also include the unseen part of the waveform.",color=gray,fontsize=10.1)
fig.savefig(ROOT/"message.png",dpi=180)
