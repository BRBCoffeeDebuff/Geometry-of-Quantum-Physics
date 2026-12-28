"""29X. The conditional energy distributions reveal the least time disturbance."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
style(plt)
rows=[r for r in read("translate-flux") if r["width"]=="2"]
p,q=([float(r[a])+float(r[b]) for r in rows] for a,b in (("A","B"),("D","C")))
rates=[float(r["mean_error"]) for r in read("translate-data") if r["width"]=="2"]
fig,(a,b)=plt.subplots(1,2,figsize=(11.75,5.0),gridspec_kw={"width_ratios":[1.17,1]})
fig.subplots_adjust(left=.075,right=.961,top=.683,bottom=.207,wspace=.3)
fig.text(.032,.917,"Telling time leaves an energy trace",weight="bold",fontsize=17)
fig.text(.032,.836,"Two frequencies, three apparatus energies. A frequency input changes to the other frequency on 40% of launches.",color=gray)
a.set_title("Energy left in the apparatus",weight="bold",loc="left",pad=12,fontsize=12)
x=np.arange(3)
for pos,r,c,lab in ((x-.18,p,blue,"Lower input"),(x+.18,q,green,"Higher input")):
    bars=a.bar(pos,np.array(r)*100,width=.335,color=c,label=lab)
    a.bar_label(bars,fmt="%g%%",padding=3,fontsize=10)
a.set_xticks(x,["0","1","2"])
a.set_xlabel("Final energy in gap units",labelpad=6)
a.set_ylim(0,65)
a.set_ylabel("Share of launches (%)")
a.legend(loc="upper center",ncol=2,fontsize=9.5,frameon=False,bbox_to_anchor=(.5,1.04))
b.set_title("Wrong return time",loc="left",weight="bold",fontsize=12,pad=12)
bars=b.bar(range(3),100*np.array(rates[:3]),color=[green,blue,orange],width=.62)
b.bar_label(bars,fmt="%.2f%%",padding=4,fontsize=10)
b.set_xticks(range(3),["Aligned","Shifted","Randomized"])
b.set_ylim(0,58)
b.set_xlabel("Initial apparatus phases",labelpad=6)
b.set_ylabel("Mean return error (%)")
b.axhline(100*rates[0],color=ink,ls="--",lw=1)
b.grid(axis="y",alpha=.12)
fig.text(.033,.029,"The same energy histograms apply to all three settings. Their mismatch fixes a minimum error. Phase alignment reaches it.",fontsize=10,color=gray)
fig.savefig(ROOT/"translate.png",dpi=180)
