"""39X. The rare-event law and an alarm it overlooks."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,ROOT,read,gray,orange,blue,green
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.35,5.55))
fig.subplots_adjust(top=.732,bottom=.236,left=.084,right=.958,wspace=.30)
fig.text(.032,.91,"A nearly empty line can be a poor detector",fontsize=19,weight="bold")
fig.text(.032,.837,"Let the apparatus use both phase components. Increasing the number of levels it handles makes the selected output cleaner.",color=gray)
rows=[z for z in read("undo-curve") if .87<float(z["r"])<.88 and int(z["n"])%2==0]
def col(k):
    return np.array([float(z[k]) for z in rows])
x=-col("log10_error")
a.plot(x,col("upper_rate"),color=gray,lw=1.9,label="Upper bound")
a.plot(x,col("rate"),color=blue,lw=2.1,label="Explicit filter")
a.axhline(col("limit")[0],color=green,linestyle="--",lw=1.4)
a.text(103,5.56,"Limit   5.960",color=green,weight="bold")
a.set(xscale="log",xticks=[2,10,100,1000],xticklabels=["2","10","100","1,000"],
      xlabel="Digits of suppression   −log₁₀(error)",ylim=(3.45,7.2),
      ylabel="Signal probability × ln(1/error)")
a.legend(frameon=False,loc="lower right",fontsize=9.3)
a.set_title("The bounds meet at small error",weight="bold",pad=11,fontsize=12)
x=col("n")
f=(x<=40)
b.plot(x[f],100*col("p")[f],'.-',lw=2,ms=7,color=blue,label="Photon input")
b.plot(x[f],100*col("dark")[f],'.-',lw=2,ms=7,color=orange,label="Blank input")
b.axvline(16,color=gray,lw=1,ls=":")
b.set(xscale="log",xticks=[2,4,8,16,32],xticklabels=["2","4","8","16","32"],yscale="log",
      yticks=[5,10,20,40,80],yticklabels=["5","10","20","40","80"],
      xlabel="Number of levels handled",ylabel="Signals per 100 trials",ylim=(4,110))
b.set_title("The filter starts favoring blanks",weight="bold",pad=11,fontsize=12)
b.legend(loc="upper right",frameon=False,fontsize=9.6)
fig.text(.032,.052,"Even cutoffs for the cubic pulse. Error means light remains after a signal on a photon launch. The upper bound permits arbitrary blank rates.",fontsize=9.7,color=gray)
fig.savefig(ROOT/"undo.png",dpi=180)
