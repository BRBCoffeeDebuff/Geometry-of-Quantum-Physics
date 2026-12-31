import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,gray,green
style(plt)
D=[r for r in read("earlierrecord-data") if float(r["x"])==.5]
def col(k):
    return [float(r[k]) for r in D]
fig,ax=plt.subplots(1,2,figsize=(10.4,4.35),layout="constrained")
t=col("r")
for k,c,lab in (("early_minus",blue,"Shrink"),("early_plus",orange,"Stretch"),("mean",gray,"All launches")):
    ax[0].plot(t,col(k),color=c,lw=2.5,label=lab)
ax[0].set(title="Inferred early fraction",ylabel="Share of total action",ylim=(0,1))
ax[0].legend(frameon=False,ncol=3,fontsize=9,loc="upper center")
ax[1].plot(t,col("physical_score"),lw=2.5,color=orange,label="Literal rescaling")
ax[1].plot(t,col("causal_score"),lw=2.5,color=green,label="Sealed linear meter")
ax[1].set(title="If this were the recorded amount",ylabel="Mean squared error about ½",ylim=(-.006,.10))
ax[1].legend(frameon=False,fontsize=10)
for a in ax:
    a.set(xlabel="Fraction of the late wave sent to the probe",xlim=(0,1))
    a.grid(alpha=.16)
fig.savefig(ROOT/"earlierrecord.png",dpi=170)
