"""Full support and finite sampling diverge rapidly with mode count."""
from common import ROOT,read,style,blue,green,orange,gray
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,5.35))
fig.subplots_adjust(left=.076,right=.963,top=.704,bottom=.17,wspace=.325)
fig.text(.042,.905,"A bad input can be almost invisible in the average",weight="bold",size=16.5)
fig.text(.042,.818,"One mode loses half its energy at full strength. A random calibration almost never excites it that strongly.",color=gray)
r=read("ensemble-data")
col=lambda k:np.array([float(v[k]) for v in r])
x=col("m")
a.semilogy(x,col("target"),lw=2.3,color=orange,marker="o",label="Specified input")
a.semilogy(x,col("mean"),lw=2.3,color=blue,marker="o",label="Random average")
a.set(xscale="log",ylabel="Mean energy shortfall in unit pulses",ylim=(1e-23,200))
a.legend(loc="lower left",frameon=False,fontsize=10)
a.set_title("Same damage, shrinking average",size=12,pad=12)
b.semilogy(x,col("visits99"),lw=2.3,marker="o",color=green)
b.axhline(1e6,color=gray,lw=1.4,ls="--")
b.text(2.1,2e6,"One million launches",color=gray,size=10)
b.set(xscale="log",ylabel="Launches for a 99% chance of one visit",ylim=(1,1e21))
b.set_title("Even reaching the affected region is costly",size=12,pad=12)
for p in a,b:
    p.set_xticks(x,labels=[str(int(i)) for i in x])
    p.minorticks_off()
    p.set_xlabel("Number of modes")
fig.savefig(ROOT/"ensemble.png",dpi=180)
