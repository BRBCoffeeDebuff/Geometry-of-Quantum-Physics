"""Show the contrast between one charged particle and many possible oscillator counts."""
from common import ROOT,read,style,blue,green,gray,orange,ink
import numpy as np
import matplotlib.pyplot as plt

style(plt)
rows=read("ripples-data")
r=np.array([float(row["r"]) for row in rows])
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,4.6),gridspec_kw={"width_ratios":[1.5,1]})
fig.subplots_adjust(left=.07,right=.965,top=.745,bottom=.17,wspace=.33)
fig.text(.07,.9,"One added electron can come with no density quanta",size=17,weight="bold")
fig.text(.07,.818,"The two drives have opposite oscillations. Counting quanta alone gives the same result for both.",color=gray)
for name,color,label in (("vacuum",blue,"None"),("one",green,"One"),("many",orange,"Two or more")):
    y=np.array([float(row[name]) for row in rows])
    a.plot(r,y,color=color,lw=2.4,label=label)
    a.scatter([.6],[y[120]],s=40,c=color,zorder=4,edgecolors="white")
a.axvline(.6,c=gray,ls=":",zorder=0)
a.axhline(1/np.e,color=green,ls="--",lw=1,alpha=.75,zorder=0)
a.set(xlabel="Width parameter  r",ylabel="Probability",xlim=(0,1),ylim=(0,1.01))
a.text(.04,.392,"One-quantum ceiling  1/e",color=green,fontsize=10)
a.legend(frameon=False,loc="upper center",bbox_to_anchor=(.58,1.045),ncol=3,fontsize=10,handlelength=1.4,columnspacing=1)
t=np.arange(1,7)
v=.6**t/np.sqrt(t)
b.bar(t-.18,v,width=.34,color=blue,label="Drive A")
b.bar(t+.18,-v,width=.34,color=orange,label="Drive B")
b.axhline(0,c=ink,lw=.9)
b.set(xlabel="Density mode",ylabel="Signed displacement",ylim=(-.68,.68),xticks=t)
b.legend(loc="upper right",frameon=False)
b.text(.95,.09,"r = 0.6",transform=b.transAxes,ha="right")
fig.savefig(ROOT/"ripples.png",dpi=180)
