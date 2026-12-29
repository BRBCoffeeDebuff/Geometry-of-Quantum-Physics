"""A tangent vector is not a procedure for making one excitation on demand."""
from common import ROOT,style,read,blue,orange,gray,green
import numpy as np
import matplotlib.pyplot as plt
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.45))
fig.subplots_adjust(left=.075,right=.964,top=.702,bottom=.18,wspace=.305)
fig.text(.044,.91,"A small false flag rate can defeat the weak-pulse limit",weight="bold",size=15.2)
fig.text(.044,.817,"An ideal parity test keeps odd totals. A false flag on just one in a thousand even totals reverses the trend.",color=gray)
r=read("silence-data")
col=lambda k:np.array([float(t[k]) for t in r])
x=col("mean")
for p,k,c,l in [(a,"odd_fidelity",blue,"Ideal odd flag"),(a,"imp_fidelity",orange,"Imperfect odd flag"),
                (b,"odd",blue,"Ideal odd flag"),(b,"imp_true",orange,"True one with imperfect flag"),(b,"plain",green,"Exact one, before filtering")]:
    p.plot(x,col(k),lw=2.1,color=c,label=l,marker="o",ms=3.5)
for p in a,b:
    p.set_xscale("log")
    p.set(xlim=(.000008,6.),xlabel="Mean units in the incident pulse")
    p.set_xticks([.0001,.001,.01,.1,1],labels=[".0001",".001",".01",".1","1"])
a.set(ylabel="One-unit fraction among flagged trials",ylim=(-.02,1.06))
b.set(ylabel="Probability per incident pulse",ylim=(-.01,.56))
a.legend(frameon=False,loc="lower center",fontsize=9,bbox_to_anchor=(.55,.02))
b.legend(frameon=False,loc="upper left",fontsize=10)
a.set_title("What is in an accepted pulse?",size=12,pad=12)
b.set_title("How often is one produced?",size=12,pad=12)
fig.savefig(ROOT/"silence.png",dpi=180)
