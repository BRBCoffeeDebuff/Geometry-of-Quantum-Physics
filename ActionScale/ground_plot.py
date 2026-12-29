"""Plot the independently checked single-frequency comparisons."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,orange,gray
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.3))
fig.subplots_adjust(left=.079,right=.967,top=.70,bottom=.17,wspace=.30)
fig.text(.045,.91,"One lowest-energy state fixes the shape of the response",size=16,weight="bold")
fig.text(.045,.82,"Both models rotate and preserve pair probabilities under common shifts. Only one has a unique ground.",color=gray)
col=lambda rows,k:np.array([float(t[k]) for t in rows])
r=read("ground-data")
x=col(r,"r")
a.plot(x,col(r,"ordinary"),color=blue,lw=2.4,label="Unique ground")
a.plot(x,col(r,"degenerate"),color=orange,marker="o",ms=4,lw=2,label="Extra stationary mode")
a.plot([.8,.8],[float(r[8][k]) for k in ("ordinary","degenerate")],color=gray,ls=":")
a.text(.84,.35,"0.141",size=10,color=gray)
a.set(xlabel="Amplitude difference",ylabel="Probability of matching the reference",ylim=(0,1.05))
a.set_title("Agree at 0.4, separate at 0.8",size=12,pad=12)
a.legend(loc="lower left",frameon=False,fontsize=10)
r=[v for v in read("ground-log") if int(v["M"])==65536 and float(v["r"])<.5]
x=col(r,"r")
for c,k,l in [(orange,"degenerate","Extra stationary mode"),(blue,"ordinary","Unique ground"),(green,"displaced","Excited reference")]:
    b.plot(x,col(r,k),marker="o",ms=5,lw=2,color=c,label=l)
b.set(xlabel="Radius of both rotating labels",ylabel="Mean cost around circle minus twice radial cost",ylim=(-.32,1.5))
b.legend(frameon=False,loc="upper left",fontsize=10)
b.set_title("A circular average exposes both failures",size=12,pad=12)
fig.savefig(ROOT/"ground.png",dpi=180)
