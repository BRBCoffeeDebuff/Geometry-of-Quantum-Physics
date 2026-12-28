"""Phase invariance and causal readout on one real trace."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,5.1))
fig.subplots_adjust(left=.075,right=.965,top=.72,bottom=.185,wspace=.32)
fig.text(.049,.91,"A common phase turn changes what has already arrived",weight="bold",size=17)
fig.text(.049,.82,"The rotated trace has a different past. Both waveforms carry one unit of total action. No future intervention is needed.",color=gray)
col=lambda r,k:np.array([float(t[k]) for t in r])
p=read("blind-delay")
a.set_xscale("log")
a.plot(col(p,"start"),col(p,"turned_past"),color=orange,lw=2.5,label="Quarter turn")
a.plot(col(p,"start"),col(p,"original_past"),color=blue,lw=2.5,label="Original")
a.axhline(.02,color=gray,ls="--",label="Decision threshold")
a.set(xlim=(.01,5),ylim=(-.004,.084),xlabel="Start of original pulse after the deadline",ylabel="Past action credit")
a.yaxis.set_major_formatter(PercentFormatter(1,0))
a.set_xticks([.01,.1,1,5],labels=[".01",".1","1","5"])
a.legend(frameon=False,loc="upper right",fontsize=10)
a.set_title("One pulse and its companion",size=12,pad=11)
r=read("blind-data")
b.set_yscale("log")
b.plot(col(r,"k"),col(r,"cost"),color=green,lw=2,marker="o")
b.set(xlim=(-.07,3.13),ylim=(2,2e9),xlabel="Oscillation rate in logarithmic time",ylabel="Required future action")
b.set_title("Cost to reproduce a chosen unit past",size=12,pad=11)
b.annotate("453 million",xy=(3,4.53e8),xytext=(1.48,2.3e8),color=green,arrowprops=dict(arrowstyle="->",color=green))
b.text(.12,2e6,"Rapid oscillations are\nexpensive to reproduce.",size=10,color=gray)
fig.savefig(ROOT/"blind.png",dpi=180)
