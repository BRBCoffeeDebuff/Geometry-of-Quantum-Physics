"""51G. Assumption-dependent witness and forecast."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.05),layout="constrained")
z=read("countback-mixtures")
s=[float(v["single"]) for v in z]
u=[float(v["grid_ceiling"]) for v in z]
a.plot(s,u,color=blue,lw=2,label="Conservative limit")
a.axvline(.8,color=gray,ls=":")
a.axhline(u[8],color=gray,ls=":")
a.fill_between(s,u,1,color=orange,alpha=.08)
a.text(.2,.94,"Excluded at this budget",color=orange)
a.set(title="What a high score implies",xlabel="Fraction of one-photon launches",ylabel="Probability of a correct sign",ylim=(.72,1))
z=read("countback-power")
b.plot([float(v["efficiency"])*100 for v in z],[float(v["joint"]) for v in z],lw=2,color=green)
b.axhline(.9,color=gray,ls=":")
b.axvline(96,color=gray,ls=":")
b.set(title="Both tests must pass",xlabel="Through efficiency of the sign receiver (%)",ylabel="Forecast probability of passing",ylim=(-.03,1.03))
fig.savefig(ROOT/"countback.png",dpi=180)
