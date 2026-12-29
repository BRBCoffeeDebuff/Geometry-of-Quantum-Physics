"""38H. The vacuum constraint separates a field processor from one measurement."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,green,gray,orange

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,4.85),layout="constrained")
d=read("anchor-curve")
x,g,q,h,s=[np.array([float(r[k]) for r in d]) for k in
        ("x","low","sign_limit","homodyne","signed_only")]
v=100*float(read("anchor-data")[0]["classical"])
a.axhline(v,color=green,lw=2,ls="--")
a.plot(x,(q-g)*100,c=orange,lw=2.5)
a.plot(x,(h-g)*100,c=blue,lw=2.2)
a.scatter(.04,(q[20]-g[20])*100,color=orange,s=44,zorder=3)
a.annotate("Fixed probe",(.04,26.85),xytext=(.018,24.65),color=orange,
           arrowprops={"arrowstyle":"->","color":orange},fontsize=10)
a.text(.06,29.15,"Two thresholds",color=blue)
a.text(.004,22.25,"Perfect field record",color=green)
a.text(.026,19.5,"Lower bound for any quantum effect",color=orange,fontsize=10)
a.set(xlim=(0,.155),ylim=(18.5,31),xlabel="Visible action in the probe",
      ylabel="Excess blank probability (percentage points)")
a.set_title("The hardest probes can look faint",loc="left",pad=13)
z=np.linspace(-4.35,4.35,2001)
from scipy.stats import norm
cuts=read("anchor-accept")[0]
u,c=[float(cuts[k]) for k in ("inner","outer")]
for l,r in [(-5,-c),(-u,u),(c,5)]:
    b.axvspan(l,r,color="#deedf7")
b.plot(z,norm.pdf(z),lw=2.2,color=gray)
for key,col in (("first",orange),("second",blue)):
    t=2*np.sqrt(float(cuts[key]))
    b.plot(z,(norm.pdf(z+t)+norm.pdf(z-t))/2,c=col,lw=2)
for i in (-3.59,0,3.59):
    b.text(i,.448,"Blank",ha="center",color=blue,fontsize=10)
b.text(-4.1,.34,"Vacuum",color=gray,fontsize=10)
b.text(-4.1,.296,"Weak pair",color=orange,fontsize=10)
b.text(-4.1,.252,"Strong pair",color=blue,fontsize=10)
b.set(xlim=(-4.35,4.35),ylim=(0,.49),xlabel="Quadrature reading in vacuum noise units",
      ylabel="Probability density")
b.set_title("The best rule for one matched quadrature",loc="left",pad=13)
fig.savefig(ROOT/"anchor.png",dpi=180)
