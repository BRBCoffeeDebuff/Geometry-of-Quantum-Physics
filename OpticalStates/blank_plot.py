"""38C. Plot the observable contrast and the failure of the fixed four-phase test at loss."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.75),layout="constrained")
d=read("blank-score")
x,y,z=[np.array([float(r[key]) for r in d]) for key in ("score","predicted","upper")]
a.fill_between(x,0,100*z,color="#e1edf6")
a.plot(x,100*z,c=blue,lw=2)
a.plot(x,100*y,c=orange,lw=2.5)
a.scatter(.5,100*float(read("blank-test")[0]["geometric_floor"]),color=orange)
a.text(.04,1.36,"Allowed by the quantum bound",color=blue)
a.text(.05,5.62,"Proposed blank law",color=orange)
a.annotate("6.59",(.5,6.59),xytext=(.61,7.58),arrowprops={"arrowstyle":"->","color":orange},color=orange)
a.set(xlim=(0,1),ylim=(0,9),xlabel="Phase calibration",ylabel="Blank probability difference (percentage points)")
a.set_title("A test using four phases",loc="left",pad=14)
d=read("blank-data")[:5]
u=np.array([float(r["efficiency"]) for r in d])
v=100*np.array([float(r["geometric_gap"]) for r in d])
b.axhline(100*z[0],color=blue,ls="--",lw=1.8)
b.axhspan(100*z[0],100*z[0]+.4,color="#e1edf6")
b.bar(range(4),v[:4],color=[orange,orange,gray,gray],width=.58)
for j,h in enumerate(v[:4]):
    b.text(j,h+.16,f"{h:.2f}",ha="center",fontsize=10)
b.set(ylabel="Predicted difference (percentage points)",xlabel="Efficiency in the proposed rule",
      xticks=range(4),xticklabels=[f"{t:.0%}" for t in u[:4]],ylim=(0,8))
b.text(2.5,5.36,"Separation lost\nat 50% efficiency",ha="center",color=gray)
b.set_title("Loss can hide the conflict",loc="left",pad=14)
fig.savefig(ROOT/"blank.png",dpi=180)
