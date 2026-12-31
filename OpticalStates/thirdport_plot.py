import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import style,blue,green,gray,orange,ROOT,read
style(plt)
q=read("thirdport-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.4),layout="constrained")
for prob,c in [("0",green),("0.25",blue),("0.68",orange),("1",gray)]:
    sub=[t for t in q if t["mode"]=="exchange" and t["B"]==prob and t["m"]!="2"]
    a.scatter([float(t["reference_overlap"]) for t in sub],[float(t["return_F"]) for t in sub],
              color=c,s=20,alpha=.6)
    a.plot([0,1],[(1-float(prob))**2,1],color=c,label=f"{100*float(prob):g}% replaced")
a.set(xlabel="Overlap probability with the reference",ylabel="Joint return probability",title="One parameter predicts new probes")
a.legend(frameon=False,fontsize=9,loc="lower right")
q=[t for t in q if t["mode"]=="rotation" and t["probe"]=="match"]
names=["Two arms","60/30/10","Equal thirds","3/47/50","70/29.9/0.1","Four arms","Five arms"]
b.barh(names,[float(t["unusual"]) for t in q],color=orange,height=.6)
b.set(xlabel="Probability of zero or two output units",title="Trying the two-site rotation")
b.invert_yaxis()
fig.savefig(ROOT/"thirdport.png",dpi=180)
