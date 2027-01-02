import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=read("twoturnmatrix-data")
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.3),layout="constrained")
def col(case,k):
    return [float(u[k]) for u in D if u["case"]==case]
t=col("sweep","angle")
a.plot(t,col("sweep","x"),color=blue,lw=2.6,label="Two electrons")
a.plot(t,col("sweep","photon"),color=orange,lw=2.6,label="Two independent photons")
a.axhline(.5,ls="--",color=gray,label="Distinguishable particles")
a.set(xlabel="Separation of pulse centers in half periods",ylabel="Probability of a split",xlim=(0,1),ylim=(-.03,1.03),
      title="Same cost, energy and channel means")
a.legend(frameon=False,loc="lower left",bbox_to_anchor=(0,.51),fontsize=9)
x=col("rotate","squared")
for i,k in enumerate(["x","y","z"]):
    b.plot(x,col("rotate",k),lw=1.5,ls="--",color=[blue,orange,green][i],label=k.upper()+" basis")
b.plot(x,col("rotate","boundary"),lw=2.6,color=gray,label="Boundary formula")
b.scatter(x[::3],col("rotate","average")[::3],s=26,facecolor="white",edgecolor=gray,zorder=4,label="Mean of three bases")
b.set(xlabel="Squared overlap of the channel directions",ylabel="Probability of a split",
      xlim=(0,1),ylim=(-.03,1.03),title="Three settings recover the predicted mean")
b.legend(frameon=False,loc="lower left",fontsize=8.4,ncol=2)
fig.savefig(ROOT/"twoturnmatrix.png",dpi=180)
