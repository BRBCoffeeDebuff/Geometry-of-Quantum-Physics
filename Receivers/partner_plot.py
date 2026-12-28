"""32C. A classical signal beats the singles cutoff but has many doubles."""
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange
import numpy as np

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,6.1))
fig.subplots_adjust(left=.079,right=.97,top=.721,bottom=.216,wspace=.27)
fig.text(.036,.921,"The same experiment gives two different answers",size=16,weight="bold")
fig.text(.036,.839,"A hidden clue about the partner station can increase the single-report rate. Keep the double reports and subtract their frequency.",color=gray)
x=np.arange(2)
for j,(label,values,c) in enumerate((("Classical ceiling",[.773333333,.66],blue),("Photon prediction",[.737775,.73486],green))):
    pos=x+(j-.5)*.355
    a.bar(pos,values,width=.326,color=c,label=label)
    for u,v in zip(pos,values):
        a.text(u,v+.017,f"{v:.3f}",ha="center",color=c,weight="bold",size=10.3)
a.axhline(.7,color=orange,lw=1.8,ls="--")
a.set(ylim=(0,.91),xticks=x,xticklabels=["Single reports","Singles minus doubles"],ylabel="Expected score per launch")
a.set_title("What the 0.70 cutoff can separate",loc="left",size=12,weight="bold",pad=13)
a.legend(frameon=False,loc="lower center",bbox_to_anchor=(.5,-.27),fontsize=9.4,ncol=2)
t=[r for r in read("partner-stress") if r["pairs"]=="0.01"]
x,y=[np.array([float(r[k]) for r in t]) for k in ("d","penalized")]
b.plot(x,y,color=blue,lw=2.6)
b.axhline(.7348598,color=green,lw=2.3)
b.axhline(.7,color=orange,lw=1.8,ls="--")
b.text(.565,.755,"Photon prediction",color=green,size=10)
b.text(.575,.657,"Decision cutoff",color=orange,size=10)
b.plot([.2,.2],[.66,.7348598],color=orange,lw=2.5,marker="o",markersize=4)
b.annotate("Test setting",xy=(.2,.65),xytext=(.31,.55),color=orange,size=10,
           arrowprops=dict(arrowstyle="->",color=orange))
b.text(.56,.948,"Classical ceiling",color=blue,size=10)
b.set(xlim=(0,1),ylim=(.45,1.02),xlabel="Largest allowed difference between local input laws",ylabel="Mean of singles minus doubles")
b.set_title("How much information can leak?",loc="left",size=12,weight="bold",pad=13)
fig.text(.036,.043,"Four receivers, independent private controls and 1% pairs. The left plot uses a variation limit of 0.20. No launch is discarded.",color=gray,size=10)
fig.savefig(ROOT/"partner.png",dpi=180)
