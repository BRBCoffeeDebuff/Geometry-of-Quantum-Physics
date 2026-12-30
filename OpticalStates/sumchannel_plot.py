"""48C. Reference-aware error and convergence of the constructive budget."""
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.25),layout="constrained")
rows=[z for z in read("sumchannel-data") if z["M"]=="8" and z["s"]=="2"]
for i,(z,c,label) in enumerate(zip(rows,[blue,orange],["Mild noise","Severe noise"])):
    a.bar([j+(i-.5)*.36 for j in range(3)],[float(z[k]) for k in ("pair","extremes","worst")],
          color=c,width=.34,label=label)
a.set_xticks([0,1,2],labels=["Two histories","Eight extremes","Worst input"])
a.set(ylabel="Trace distance from the intended state",ylim=(0,1.05))
a.set_title("A pair can miss a larger error",fontsize=13,weight="bold")
a.legend(frameon=False,loc="upper left",fontsize=9)
for M,c in [(8,orange),(128,green),(8192,blue)]:
    r=[z for z in read("sumchannel-cost") if int(z["M"])==M]
    b.semilogx([float(z["eps"]) for z in r],[float(z["scaled"]) for z in r],
               lw=2,color=c,marker="o",label=str(M)+" bins")
b.axhline(1,color=gray,ls=":")
b.invert_xaxis()
b.set(ylim=(0,5.2),xlabel="Error budget (log scale)",ylabel="Excitation per bin × error budget")
b.set_title("The full measurement has the same leading cost",fontsize=11.5,weight="bold")
b.legend(frameon=False)
fig.savefig(ROOT/"sumchannel.png",dpi=180)
