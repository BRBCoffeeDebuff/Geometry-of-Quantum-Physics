"""48J. Initial fractions and one net excitation."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import exp
from common import read,style,ROOT,blue,green,orange,ink

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.15),layout="constrained")
s=[float(r['prob']) for r in read("onemove-splits") if r["N"]=="32"]
a.bar(range(32),s,width=.78,color=[orange]+[blue]*30+[orange])
a.set(xlabel='Initial excitation count in receiver',ylabel='Chance of exactly one net gain',
      xticks=[0,5,10,15,20,25,31],ylim=(0,.42))
a.set_title("Two initial splits tie for first",weight='bold',pad=11)
s=read("onemove-data")[2:]
for key,c,label in [('edge',orange,'Best split'),('best_inside',blue,'Best interior split'),('quarter',green,'Quarter in receiver, rounded down')]:
    b.semilogx([int(r["N"]) for r in s],[float(r[key]) for r in s],lw=1.7,color=c,label=label)
b.axhline(exp(-1),color=ink,ls=':')
b.set(xlabel="Total number of excitations",ylabel="Chance of exactly one net gain",ylim=(-.015,.6))
b.set_title("The optimum approaches 1/e",weight='bold',pad=11)
b.legend(frameon=False,loc='upper right',fontsize=9)
fig.savefig(ROOT/"onemove.png",dpi=180)
