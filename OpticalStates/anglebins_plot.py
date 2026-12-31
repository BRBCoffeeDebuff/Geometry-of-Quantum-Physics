"""51V. A measurement with three output values."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.2),layout="constrained")
rows=read("anglebins-curve")
v=lambda k:[float(x[k]) for x in rows]
for key,col,lab in [("qubit",gray,"Two-level trial"),("compressed",orange,"Best binned phase"),
                    ("direct",blue,"Direct three-value trial")]:
    a.plot(v("B"),v(key),lw=2,color=col,label=lab)
a.set(title="Same memory, two candidate times",xlabel="Mean excitation",ylabel="Average error",ylim=(.08,.49))
a.legend(frameon=False,fontsize=9)
rows=[r for r in read("anglebins-receiver") if int(r["n"])==128]
j=list(range(3))
for i,key in enumerate(["irregular","regular","improved"]):
    ys=v(key)
    b.bar([x+(i-1)*.24 for x in j],ys,width=.225,color=[gray,orange,blue][i],
          label=["Irregular bins","Equal bins","Direct improvement"][i])
b.set(xticks=j,xticklabels=["2 times, 3","2 times, 4","3 times, 4"],ylim=(0,.405),
      xlabel="Candidates and saved values",ylabel="Error at fixed input",title="Changing only the detector")
b.legend(frameon=False,fontsize=9,loc="upper left")
fig.savefig(ROOT/"anglebins.png",dpi=180)
