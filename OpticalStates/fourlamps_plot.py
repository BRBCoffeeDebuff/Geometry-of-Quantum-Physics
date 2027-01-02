"""50W. Which lamps can light, and what does it cost?"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
r=read("fourlamps-data")
def col(k):
    return [float(z[k]) for z in r]

fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
for i,(axis,s) in enumerate([(0,1),(0,-1),(1,1),(1,-1)]):
    for j,signs in enumerate([(-1,-1),(-1,1),(1,-1),(1,1)]):
        bright=signs[axis]==s
        a.scatter(j,i,650,color=green if bright else "#ecf1f4",edgecolors="white")
        if bright:
            a.text(j,i,"½",color="white",ha="center",va="center",fontsize=13)
a.set(xticks=range(4),xticklabels=["− −","− +","+ −","+ +"],yticks=range(4),
      yticklabels=["Right","Left","Up","Down"],xlim=(-.5,3.5),ylim=(3.5,-.5),
      xlabel="Signs printed on each output",title="Two lit ports agree on the answer")
for k,c,label in [("fixed_mean",blue,"Optimized count mixture"),("balanced",green,"Balanced coherent"),
                  ("single",orange,"One signal path"),("fluctuating",gray,"Blank or twice as bright")]:
    b.plot(col("B"),col(k),color=c,label=label,lw=2)
b.set(title="Everything sent counts",xlabel="Mean photons including the clock",ylabel="Probability of correct sign")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"fourlamps.png",dpi=180)
