"""A repeated tap and a finite precision problem."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,orange,green,gray,ink

style(plt)
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.8,4.8))
fig.subplots_adjust(left=.08,right=.97,bottom=.18,top=.78,wspace=.33)
fig.suptitle("What a second split can reveal",x=.025,y=.97,ha="left",fontsize=18,weight="bold")
x = np.linspace(0,1,501)
a = ((1+x)/2)**3
b = (1+x**3)/8+.75*x**1.5
ax.plot(x,100*(a-b),lw=2.7,color=blue)
ax.plot(.25,100*(.625**3-.220703125),"o",ms=8,color=orange)
ax.annotate("2.34 points",(.25,2.34375),(.42,2.31),
            arrowprops=dict(arrowstyle="->",color=orange),color=orange)
ax.set(xlabel="Fraction left after the tap",ylabel="Quiet probability gap in percentage points",
       xlim=(0,1),ylim=(-.12,2.7))
ax.set_title("A    Three units, balanced split",loc="left",weight="bold",pad=13)
ax.text(.05,.3,"Ordinary minus altered allocation",color=blue,fontsize=10)
cert = [t for t in read("retap-cert") if t["fraction"]=="0.50" and float(t["required_max_error"])]
x = np.arange(len(cert))
y = [float(t["required_max_error"]) for t in cert]
bx.semilogy(x,y,"o-",ms=7,color=green,label="Proven lower bound")
for n,c in [(24,orange),(384,blue)]:
    vals = [float(t["max_error"]) for t in read("retap-grid")
            if t["fraction"]=="0.50" and int(t["intervals"])==n and float(t["total"])%1]
    bx.semilogy(x,vals,"^--",ms=6,lw=1.3,color=c,label=f"Fit on {n} intervals")
bx.set(ylabel="Largest absolute probability error",xlabel="Assumed total in calibrated units",
       xticks=x,xticklabels=[str(float(t["total"])) for t in cert],ylim=(1e-20,.45),
       yticks=[10.**(-k) for k in range(0,20,4)])
bx.legend(frameon=False,fontsize=9,loc="lower left")
bx.set_title("B    Fractional totals can look whole",loc="left",weight="bold",pad=13)
fig.text(.026,.025,"B uses exact target probabilities. Fitted laws provide upper bounds on the best possible agreement error.",size=10,color=gray)
fig.savefig(ROOT/"retap.png",dpi=180)
