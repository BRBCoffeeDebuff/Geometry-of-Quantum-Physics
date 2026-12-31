"""48B. A correct sum and the cost of preserving phase."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,green,gray,ROOT
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.2),layout="constrained")
r=[z for z in read("quietsum-check") if z["A"]=="1" and z["d"]=="1"]
x=np.linspace(-np.pi,np.pi,300)
for z,c,label in zip(r[:2],(orange,blue),("Vacuum differences","Squeezed differences")):
    a.plot(x,(1-float(z["measured"])*np.cos(x))/2,color=c,lw=2.3,label=label)
a.plot(x,(1-np.cos(x))/2,ls=":",color=green,label="Both ports, corrected")
a.set_xticks([-np.pi,0,np.pi],labels=["−π","0","π"])
a.set(ylim=(0,1.04),xlabel="Source phase",ylabel="Probability at the dark output")
a.set_title("Same total, different interference",weight="bold",fontsize=13)
a.legend(frameon=False,fontsize=9,loc="upper center")
r=[z for z in read("quietsum-data") if z["A"]=="1" and z["M"]=="65536"]
for key,c,label in [("scaled_low",orange,"Necessary"),("scaled_high",blue,"Sufficient")]:
    b.semilogx([float(z["epsilon"]) for z in r],[float(z[key]) for z in r],color=c,marker="o",lw=2,label=label)
b.axhline(.25,ls=":",lw=1.6,color=gray)
b.invert_xaxis()
b.set(ylim=(0,.29),xlabel="Allowed loss of visibility (log scale)",ylabel="Excitation per bin × allowed loss")
b.set_title("The price of hiding the schedule",fontsize=13,weight="bold")
b.legend(frameon=False,loc="lower right")
fig.savefig(ROOT/"quietsum.png",dpi=180)
