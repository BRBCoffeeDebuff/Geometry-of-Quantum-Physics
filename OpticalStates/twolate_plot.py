import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,orange,green,gray
style(plt)
D=[r for r in read("twolate-data") if r["case"]=="half"]
fig,ax=plt.subplots(1,2,figsize=(10.7,4.35),layout="constrained")
labels=["Fixed half","Whole mixture","Moved half","Shared noise"]
ax[0].barh(labels,[.50,.68,.68,.68],color=[blue,green,orange,orange],height=.56)
ax[0].invert_yaxis()
for i,p in enumerate([.50,.68,.68,.68]):
    ax[0].text(p+.014,i,f"{100*p:.0f}%",va="center",color=gray,weight="bold")
ax[0].set(title="Same marginal on both meters",xlim=(0,.85),xlabel="Chance the two answers agree")
for s,c in ((0.,blue),(.3,orange),(.6,green)):
    R=[r for r in D if float(r["side_share"])==s]
    ax[1].plot([float(r["moved"]) for r in R],[float(r["optimum"]) for r in R],color=c,
               lw=2.2,marker="o",ms=4,label="Extra bias "+format(.18*s,".3f"))
ax[1].legend(frameon=False,fontsize=9)
ax[1].set(title="Minimum remaining discrepancy",xlabel="Mean absolute change in action",ylabel="Total variation distance",ylim=(-.007,.2))
ax[1].grid(alpha=.16)
fig.savefig(ROOT/"twolate.png",dpi=170)
