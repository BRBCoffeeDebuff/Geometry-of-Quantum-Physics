import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,style,read,blue,green,orange
style(plt)
rows=read("beattime-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.05),layout="constrained")
def series(tag):
    q=[r for r in rows if r["case"]==tag and int(r["n"])<24]
    return (np.array([(int(r["n"])-1)/2 for r in q]),np.array([float(r["beat"]) for r in q]))
x,y=series("shortest")
a.plot(x,y,"o-",color=blue,ms=5,label="Four reading times")
x,y=series("grid_lp")
a.scatter(x,y,marker="o",s=70,facecolors="none",edgecolors=green,label="Independent optimization")
x,y=series("same_box")
a.scatter(x,y,marker="x",color=orange,s=46,label="Same span, phase still visible")
a.axhline(1,ls=":",c="gray",lw=1)
a.set(xlabel="Lower frequency in units of the beat",ylabel="Fraction of beat amplitude retained",
      title="Hiding the common phase",ylim=(.49,1.03),xticks=[1,2,3,5,8,11])
a.legend(loc="lower right",frameon=False,fontsize=9)
u=np.array([0,1,2,3])/6
w=np.array([1,2,2,1])/6
x=np.linspace(0,5,801)
amp=abs(np.exp(2j*np.pi*np.outer(x,u))@w)
b.plot(x,amp,c=blue,lw=2)
b.scatter([2,3,4],[0]*3,c=orange,label="Common phase terms",zorder=3)
b.scatter([1],[1/np.sqrt(3)],c=green,zorder=3,label="Beat")
b.annotate("57.7%",(1,1/np.sqrt(3)),xytext=(8,5),textcoords="offset points",color=green)
b.set(xlabel="Frequency in units of the beat",ylabel="Amplitude response",
      title="One tone at twice the other",ylim=(-.055,1.03))
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"beattime.png",dpi=180)
