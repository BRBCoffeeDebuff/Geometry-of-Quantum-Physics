"""Same intensity, distinct transfer of polarization in a finite cone."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, ink, green, blue, orange, gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.85),sharey=True)
fig.subplots_adjust(left=.18,right=.96,bottom=.236,top=.715,wspace=.14)
fig.text(.044,.914,"What emerges where an ideal dipole would be dark?",size=16,weight="bold")
fig.text(.044,.838,"Switch between two incident polarizations. Look into a 3° cone along the first, then analyze each outgoing ray.",color=gray)
models = ("scalar","diagonal","electron","mix")
names = ("Spinless charge","Fitted wave rule","Free electron","Mixed waves")
t = {r["model"]:r for r in read("cone-data") if r["x"]=="0.35" and r["angle"]=="3" and r["skew"]=="0"}
sample = {r["model"]:r for r in read("cone-test") if r["seed"]=="3114002"}
y = np.arange(len(names))[::-1]
for ax,key,label,limit in ((a,"dark","First setting, either output",5.45),
                           (b,"joint","First setting, perpendicular output",2.86)):
    series = np.array([float(t[k][key]) for k in models])*100
    sim = np.array([float(sample[k][key]) for k in models])*100
    ax.barh(y,series,height=.50,color=[gray,orange,blue,green])
    ax.scatter(sim,y,color="white",ec=ink,lw=1.2,s=42,zorder=5)
    for line,(i,m) in enumerate(zip(y,series)):
        ax.text(m+.039*limit,i,f"{m:.2f}%",va="center",fontsize=10)
    ax.set_yticks(y,names)
    ax.tick_params(axis="y",length=0,pad=12)
    ax.set(xlim=(0,limit),ylim=(-.55,3.55),xlabel="Share of all complete records (%)")
    ax.grid(axis="x",alpha=.16)
    ax.set_axisbelow(True)
    ax.set_title(label,loc="left",weight="bold",size=11.7,pad=12)
b.axvline(1.4,ls=(0,(3,3)),lw=1.1,color=ink)
fig.text(.044,.082,"Bars give the two readings at an incident energy of 0.35 times the rest energy. White dots show simulated counts.",color=gray,size=10)
fig.text(.044,.037,"The dashed line is one part of the joint test. Mixing the two polarizations can reproduce both electron readings.",color=gray,size=10)
fig.savefig(ROOT/"cone.png",dpi=180)
