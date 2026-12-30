"""46Z. One clock detects a shared offset but has weak spatial resolution."""
import matplotlib.pyplot as plt
from common import read,style,ROOT,blue,green,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,4.7))
t=read("phasewitness-test")
y=[float(i['floor'])*100 for i in t]
a.barh([2,1,0],y,color=[blue,green,orange],height=.49)
for i,v in enumerate(y):
    a.text(v+.009,2-i,f"{v:.3f}%",va="center",fontsize=10.5)
a.axvline(.04,c=gray,ls=":")
a.text(.05,2.48,"Twice the assumed bias",color=gray,fontsize=10)
a.set_yticks([2,1,0],["49-path fault","Total error","Wrong receiver"])
a.set(xlim=(0,.54),ylim=(-.58,2.8),xlabel="Dark outcomes per hundred launches")
a.set_title("A bypass reveals a hidden phase",loc="left",weight="bold",fontsize=11.8)
r=read("phasewitness-data")
n=[int(x["paths"]) for x in r]
b.loglog(n,[float(x["miss"]) for x in r],marker="o",lw=2,c=blue,label="Example with 20% misplaced")
b.loglog(n,[float(x["guaranteed"]) for x in r],lw=2,c=orange,label="Guaranteed minimum")
b.axhline(.0004,c=gray,ls=":")
b.text(14,.00087,"Twice the assumed bias",color=gray,fontsize=10)
b.set(xlabel="Number of receiver labels",ylabel="Probability per launch",ylim=(1.e-13,.12))
b.legend(loc="lower left",frameon=False,fontsize=9)
b.set_title("Nearby labels are still hard to tell apart",loc="left",weight="bold",fontsize=11.8)
fig.tight_layout(pad=1.3,w_pad=2)
fig.savefig(ROOT/"phasewitness.png",dpi=180)
