import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,ROOT,blue,green,orange,gray,style

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.4,4.1),layout="constrained")
a=axes[0]
r=[v for v in read("whichbypass-data") if v["tag"]=="real" and v["degree"]==v["charge"]]
x=[int(v["degree"]) for v in r]
for key,label,color in [("ordinary","Added paths",blue),("whole","Separate whole-wave control",orange)]:
    a.plot(x,[float(v[key]) for v in r],"o-",label=label,color=color)
a.set(xlabel="Degree",ylabel="Dark fraction",xticks=x,title="Two ways to build a bypass",ylim=(0,.50))
a.legend(frameon=False,loc="lower right",fontsize=9)
a=axes[1]
for act,label,color,mark in [("swap","Move each arm to an empty slot",orange,"o-"),("flip","Reverse each arm's sign",green,"s--")]:
    r=[v for v in read("whichbypass-corners") if v["action"]==act and v["degree"]==v["charge"]]
    a.plot(x,[float(v["whole"]) for v in r],mark,color=color,label=label,ms=5)
a.set(xlabel="Degree",ylabel="Double-dark fraction",xticks=x,title="Four histories on a separate control",ylim=(-.03,.69))
a.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"whichbypass.png",dpi=180)
