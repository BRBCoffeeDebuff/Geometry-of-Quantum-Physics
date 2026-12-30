"""45P. Probability distance from full to half power and the double floor."""
import numpy as np
import matplotlib.pyplot as plt
from common import style,blue,green,orange,gray,ROOT
from halfway import floor,ceiling
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,4.6))
x=np.linspace(0,1,351)
a.plot(x,[ceiling(t,.75) for t in x],lw=2.4,c=blue)
a.fill_between(x,[1-ceiling(1-t,.75) for t in x],[ceiling(t,.75) for t in x],color=blue,alpha=.1)
a.plot(x,[1-ceiling(1-t,.75) for t in x],c=blue,lw=1.1)
a.scatter(.4,.8,s=45,c=orange,zorder=4)
a.text(.44,.765,"(0.40, 0.80)",color=orange)
a.set(xlabel="Half-power probability",ylabel="Full-power probability",xlim=(0,1),ylim=(0,1.04))
a.set_title("The separate readings can fit",loc="left",fontsize=12.5,weight="bold")
r=np.linspace(.5,1,151)
for s,c in [(.5,gray),(.75,blue),(.9,green)]:
    b.plot(r,[floor(2*v,s) for v in r],lw=2.35,c=c,label=f"{s:.2f}")
b.scatter(.8,floor(1.6,.75),c=orange,zorder=4)
b.annotate("8.63%",xy=(.8,floor(1.6,.75)),xytext=(.7,.2),color=orange,
           arrowprops=dict(arrowstyle="->",color=orange))
b.legend(frameon=False,title="Squared overlap",loc="upper left",fontsize=9.5,title_fontsize=10)
b.set(xlabel="Mean of the two full-power rates",ylabel="Least chance of both clicking at balance",
      xlim=(.5,1),ylim=(-.023,.86))
b.set_title("The same geometry puts a floor on doubles",loc="left",fontsize=12.5,weight="bold")
for ax in (a,b):
    ax.grid(alpha=.16)
fig.tight_layout(pad=1.3,w_pad=1.8)
fig.savefig(ROOT/"halfway.png",dpi=180)
