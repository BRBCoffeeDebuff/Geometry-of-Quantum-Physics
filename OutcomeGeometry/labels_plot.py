"""Compare physical record bases and illustrate how quickly a small signal disappears."""
import matplotlib.pyplot as plt
from scipy.special import i0e
import numpy as np
from common import style,read,ROOT,blue,orange,green,gray

style(plt)
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.7,4.9))
fig.subplots_adjust(left=.082,right=.97,bottom=.205,top=.755,wspace=.28)
fig.suptitle("Can matching records reveal the energy steps?",x=.035,
             ha="left",y=.965,weight="bold",fontsize=17)
x = np.linspace(0,1.5,401)
y = i0e(2*x)*i0e(2*(1.5-x))
w = y-.5*np.exp(-3)*(2*x-1.5)**2
ax.plot(x,100*y,color=blue,lw=2.5,label="Separate modes")
ax.plot(x,100*w,color=orange,lw=2.5,label="Rotated one-unit readings")
test = read("labels-test")[0]
for val,c in [("ordinary",blue),("mixed",orange)]:
    ax.plot(.25,100*float(test[val]),"o",ms=7,color=c)
ax.annotate("Same answer",(.75,100*i0e(1.5)**2),(.84,19.25),
            arrowprops=dict(arrowstyle="->"),fontsize=10)
ax.set(xlim=(0,1.5),ylim=(11,30),ylabel="Identical records in a pair (%)",
       xlabel="Mean action in first mode")
ax.legend(frameon=False,fontsize=9,loc="upper center")
ax.set_title("A    Vary the division of 1.5 units",loc="left",weight="bold",pad=13)
for k,c in [(1,blue),(3,green),(6,orange)]:
    a=[r for r in read("labels-low") if int(r["lower"])==k]
    bx.loglog([float(r["t"]) for r in a],[float(r["gap"]) for r in a],
              "o-",lw=2,ms=5,color=c,label=f"Mix {k} and {k+1}")
bx.set(xlabel="Mean action in one mode",ylabel="Change in probability of agreement",
       ylim=(1e-36,.5),yticks=[10.**(-k) for k in range(0,37,6)])
bx.set_title("B    Faint pulses hide higher steps",loc="left",weight="bold",pad=13)
bx.legend(frameon=False,loc="lower right",fontsize=9)
fig.text(.035,.03,"A uses independently randomized phases. B shows the cost of rotating two higher readings in an idealized detector.",color=gray,size=10)
fig.savefig(ROOT/"labels.png",dpi=180)
