"""Compare two experimental limitations of independent copies."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,ROOT,style,blue,orange,gray,ink,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,4.9))
fig.subplots_adjust(left=.085,right=.97,top=.71,bottom=.20,wspace=.31)
fig.text(.05,.91,"A swap can reveal the hidden pairing without a shared phase",weight="bold",size=17)
fig.text(.05,.82,"Each copy looks thermal. The test needs independence and sensitivity to the degrees of freedom that are exchanged.",color=gray)
rows=read("swap-controls")
pos=np.arange(3)
for j,(name,c) in enumerate((("straight",blue),("cross",orange))):
    y=[float(next(r for r in rows if r["case"]==name and r["preparation"]==p)["score"]) for p in ("independent","hot_copy","shared_10pct")]
    a.bar(pos+(j-.5)*.31,y,width=.28,color=c,label=name.title())
a.set_xticks(pos,["Independent","Warmer\nsecond copy","10% shared\nlabels"])
a.axhline(0,color=gray,lw=1)
a.set(ylabel="Expected signed score",ylim=(-.023,.040))
a.set_title("Correlations can give a false signal",size=12,pad=12)
a.legend(frameon=False,loc="upper left",ncol=2)
data=[r for r in read("swap-test") if r["case"]=="cross"]
col=lambda k:np.array([float(r[k]) for r in data])
b.set_xscale("log",base=2)
b.plot(col("spectator"),col("expected"),color=orange,lw=2.4,marker="o",label="Crossed, exact")
b.errorbar(col("spectator"),col("measured"),yerr=2*col("se"),fmt=".",color=ink,capsize=3,label="Simulation ± 2 SE")
b.axhline(.004,color=gray,ls="--",label="Decision threshold")
b.set_xticks([1,2,4,8,16,32,64],labels=["1","2","4","8","16","32","64"])
b.set(xlabel="Number of equally likely spectator labels",ylabel="Signed score",ylim=(-.001,.010))
b.set_title("Unrelated labels dilute the difference",size=12,pad=12)
b.legend(frameon=False,loc="upper right",fontsize=10)
fig.savefig(ROOT/"swap.png",dpi=180)
