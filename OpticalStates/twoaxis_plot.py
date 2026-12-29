"""39W. Separate how often the signal appears from what is left."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,gray,orange,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.9,5.38))
fig.subplots_adjust(top=.735,bottom=.236,left=.08,right=.96,wspace=.30)
fig.text(.037,.91,"Two readings of the same outgoing wave",fontsize=19,weight="bold")
fig.text(.037,.837,"Send in one photon. Keep the two meter couplings fixed and change the relative phase used to select trials.",color=gray)
rows=read("twoaxis-curve")
for j,color,which in [(1,blue,"Plus"),(-1,orange,"Minus")]:
    r=[z for z in rows if int(z["sign"])==j]
    def col(s):
        return np.array([float(z[s]) for z in r])
    x=col("k")
    y=100*col("hit")
    for ax,v in [(a,y),(b,col("number"))]:
        ax.plot(x,v,lw=2.4,color=color,label=which)
        ax.scatter(x[19],v[19],s=46,color=color,edgecolors="white",zorder=5)
    if j==1:
        a.fill_between(x,y*col("vacuum"),color=green,alpha=.21,label="Plus and empty field")
a.set_title("How often does the meter signal?",weight="bold",pad=11,fontsize=12)
b.set_title("What leaves on those trials?",weight="bold",pad=11,fontsize=12)
for ax in a,b:
    ax.set(xlabel="Coupling strength   k",xlim=(0,1))
    ax.axvline(.2,ls=":",color=gray,alpha=.65,lw=1)
a.set(ylabel="Signals per 100 launches",ylim=(0,22))
a.legend(ncol=3,loc="upper left",fontsize=8.8,frameon=False,columnspacing=1.2)
b.set(ylabel="Mean outgoing photon number",ylim=(-.04,2.54))
b.axhline(1.,ls="--",lw=1,color=gray)
b.text(.48,1.09,"Input",color=gray)
b.text(.26,1.70,"Minus    1.997",color=orange,weight="bold")
b.text(.26,.34,"Plus    0.105",color=blue,weight="bold")
fig.text(.037,.053,"Dots mark the primary setting. Ignoring the meter result gives the same mean for both choices, 1.08 photons at k = 0.2.",color=gray,fontsize=9.8)
fig.savefig(ROOT/"twoaxis.png",dpi=180)
