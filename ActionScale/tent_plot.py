"""Two conditions that none of the prespecified notched pulses passes."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.15,5.24))
fig.subplots_adjust(left=.073,right=.96,top=.71,bottom=.18,wspace=.32)
fig.text(.043,.91,"Narrowing the dip improves separation but raises the peak field",weight="bold",size=16)
fig.text(.043,.82,"Each input has the same total action. None of these seven shapes clears both requirements.",color=gray)
col=lambda r,k:np.array([float(t[k]) for t in r])
r=read("tent-data")
x=col(r,"inverse_a")
a.set_xscale("log",base=2)
a.axhline(.014,color=gray,ls="--",lw=1.4)
a.plot(x,1-col(r,"response"),marker="o",color=blue,lw=2.6)
a.axvline(16,color=gray,lw=.7,ls=":")
a.set_xticks(x,labels=[str(int(v)) for v in x])
a.set(xlim=(1.75,150),ylim=(0,.023),xlabel="Inverse distance from the dip to each peak",ylabel="Minimum shortfall of the weaker response")
a.yaxis.set_major_formatter(PercentFormatter(1,1))
a.set_title("Sensitivity gap needed for the test",size=12,pad=11)
a.text(2.05,.0148,"Required gap of 1.4%",size=10,color=gray)
a.annotate("Primary shape",xy=(16,.01328),xytext=(18,.006),color=ink,arrowprops=dict(arrowstyle="->",color=ink))
p=read("tent-wave")
for m,color in ((16,blue),(32,orange)):
    r=[v for v in p if v["inverse_a"]==str(m)]
    b.plot(col(r,"time"),col(r,"v"),color=color,label=f"Peak at 1/{m}",lw=2.3)
for y in (-6,6):
    b.axhline(y,color=gray,lw=1.4,ls="--")
b.set(xlim=(-.28,.31),ylim=(-7,7.7),xlabel="Time relative to the early deadline",ylabel="Signed field for the unit template")
b.set_title("Source waveform near the deadline",size=12,pad=11)
b.legend(frameon=False,loc="upper left",fontsize=9.6,bbox_to_anchor=(0,.9))
b.text(.08,-5.45,"Peak limit",size=10,color=gray)
fig.savefig(ROOT/"tent.png",dpi=180)
