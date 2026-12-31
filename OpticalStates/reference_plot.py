"""39G. Scores are dimensionless linear combinations of four rates."""
import numpy as np
import matplotlib.pyplot as plt
from common import read,style,ROOT,ink,blue,green,gray,orange

style(plt)
rows=read("reference-profile")
u,loose,sharp=([float(r[key])*scale for r in rows] for key,scale in
               (("u",1),("loose",100),("score",100)))
r=read("reference-data")[0]
fig,ax=plt.subplots(figsize=(10.5,5.55))
fig.subplots_adjust(top=.74,bottom=.22,left=.09,right=.96)
fig.text(.038,.91,"How well could any receiver make a laser score?",fontsize=18,weight="bold")
fig.text(.04,.834,"The receiver can behave differently at every photon number. Its rule must stay fixed across all four runs.",color=gray)
ax.plot(u,loose,ls="--",color=gray,lw=1.8)
ax.plot(u,sharp,color=blue,lw=2.6)
ax.axhline(100*float(r["floor"]),color=green,lw=2)
ax.scatter([np.sqrt(2)],[100*float(r["ceiling"])],s=75,zorder=4,color=blue,edgecolors="white")
ax.text(.04,18.25,"One photon with the proposed sweep   17.46",weight="bold",color=green,fontsize=10)
ax.text(1.45,8.72,"Sharp limit   8.12",weight="bold",color=blue,fontsize=10)
ax.text(1.86,14.02,"Loose upper bound",color=gray,fontsize=10)
ax.axhline(0,lw=.8,color=gray,alpha=.5)
ax.set(xlim=(0,3),ylim=(-4.5,20.5),xlabel="Mean photon number of the unknown coherent pulse",
       ylabel="Score per 100 launches in each arm")
fig.text(.04,.055,"Model predictions. Subtract bright flags, 80% of the reference hits and all vacuum hits from the unknown pulse hits.",color=gray,fontsize=10)
fig.savefig(ROOT/"reference.png",dpi=180)
