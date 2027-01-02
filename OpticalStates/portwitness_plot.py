import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,green,gray,orange,ROOT,read
style(plt)
q=[t for t in read("portwitness-data") if t["p"]=="0.7" and t["c"]=="0.9" and
    t["divert"]=="1" and t["state"]=="sine"]
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.2),layout="constrained")
for key,c,l in [("pointer_left",blue,"Left input flag"),("receipt_left",orange,"Left energy receipt"),("return_F",green,"Reserve return")]:
    a.plot([int(t["K"]) for t in q],[float(t[key]) for t in q],"o-",color=c,label=l)
a.set(xscale="log",xticks=[1,4,16,64],xticklabels=[1,4,16,64],ylim=(-.04,1.05),
      xlabel="Total ticks in shared reserve",ylabel="Probability",title="70% arrive on the left")
a.legend(frameon=False,fontsize=9,loc="center right")
for key,c,l in [("mismatch",orange,"All changes of port"),("unambiguous_mismatch",blue,"Certified by the screen")]:
    b.plot([int(t["K"]) for t in q],[float(t[key]) for t in q],"o-",color=c,label=l)
b.set(xscale="log",xticks=[1,4,16,64],xticklabels=[1,4,16,64],ylim=(0,.77),
      xlabel="Total ticks in shared reserve",ylabel="Probability per launch",title="A weak witness sees only some changes")
b.legend(frameon=False,fontsize=9,loc="center")
fig.savefig(ROOT/"portwitness.png",dpi=180)
