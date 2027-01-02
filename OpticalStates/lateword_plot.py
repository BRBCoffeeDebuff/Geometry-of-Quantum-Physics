import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,style,blue,green,orange,gray
style(plt)
data=read("lateword-data")
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.3),layout="constrained")
t=[d for d in data if d["case"]=="split"]
for key,label,c in [("width_bound","Bound from count and calibration",blue),
                    ("trace_ceiling","Limit for this encoding",gray),("receiver","A working reader",green)]:
    a.plot([float(d["large"]) for d in t],[float(d[key]) for d in t],color=c,label=label,lw=2)
t=[d for d in data if d["case"]=="fast"]
a.scatter([float(d["large"]) for d in t],[1.]*len(t),color=orange,marker="D",label="Extra sensitive tags")
a.set(title="A definite division before the switches",xlabel="Fraction sent to the largest arm",ylabel="Probability of reading the late word",ylim=(.24,1.06))
a.legend(frameon=False,fontsize=8.4,loc="upper center",bbox_to_anchor=(.5,-.15),ncol=2,columnspacing=1.,handlelength=1.7)
t=[d for d in data if d["case"]=="coherent"]
b.plot([float(d["parameter"]) for d in t],[float(d["turnback"]) for d in t],color=green,lw=2.4)
b.axhline(1/3,ls=":",color=gray)
b.text(.4,.35,"Blind guess",color=gray)
b.set(title="One excitation on three coherent arms",xlabel="Fraction of the meter rotation undone",ylabel="Probability of reading the late word",ylim=(.24,1.06))
fig.savefig(ROOT/"lateword.png",dpi=180)
