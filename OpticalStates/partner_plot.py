"""38B. Physical waveforms and finite-duration residuals."""
import matplotlib.pyplot as plt
from common import ROOT,read,blue,orange,green,style,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.6),layout="constrained")
d=read("partner-drives")
t=[float(r["time"]) for r in d]
for key,title,col in (("first","First field",blue),("second","Companion field",orange)):
    a.plot(t,[float(r[key]) for r in d],color=col,lw=2.4,label=title)
a.axvline(1,color=gray,lw=1,ls=":")
a.set(xlim=(0,3),xlabel="Time in units of the deadline",ylabel="Signed drive amplitude")
a.text(1.08,.77,"Deadline",color=gray)
a.legend(frameon=False,loc="upper right",fontsize=10)
a.set_title("Two finite-energy drives",loc="left",pad=11)
p=[r for r in read("partner-grid") if r["samples_per_unit"]=="512"]
x=[int(r["R"]) for r in p]
b.plot(x,[float(r["without_companion"]) for r in p],"o-",color=orange,label="Without companion")
b.plot(x,[float(r["measured_excess"])+float(r["preclosure_residual"]) for r in p],"o-",color=green,label="With companion")
b.set(xscale="log",yscale="log",xticks=x,xticklabels=[str(j) for j in x],
      xlabel="Time when balancing starts",ylabel="Action measured after the deadline")
b.minorticks_off()
b.legend(frameon=False,fontsize=10,loc="lower left")
b.set_title("Allowing a longer preparation",loc="left",pad=11)
fig.savefig(ROOT/"partner.png",dpi=180)
