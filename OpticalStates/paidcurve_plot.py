"""51F. Fixed total count and optimal mixtures."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,orange,gray

style(plt)
z=read("paidcurve-budget")
fig,(a,b)=plt.subplots(1,2,figsize=(11,4),layout="constrained")
for key,label,col in [("error","Adjacent counts",green),("poisson","Poisson counts, optimized sectors",orange)]:
    a.semilogy([float(v["B"]) for v in z],[float(v[key]) for v in z],label=label,color=col,lw=2)
a.axvspan(0,2,color=green,alpha=.07)
a.set(title="Clock included in the total",xlabel="Mean photon number",ylabel="Probability of wrong sign")
a.legend(frameon=False,fontsize=9)
z=read("paidcurve-disk")
b.plot([float(v["u"]) for v in z],[float(v["peak"]) for v in z],lw=2,color=blue)
b.axhline(22/9,color=gray,ls=":",label="Semicircle value")
b.set(title="Independent test for two photons",xlabel="Scaled first harmonic of decision",ylabel="Best squared contrast in scaled units")
b.legend(frameon=False,fontsize=9)
fig.savefig(ROOT/"paidcurve.png",dpi=180)
