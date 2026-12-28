"""Single peak, response separation and the cost of an unnecessary zero."""
from common import read,ROOT,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,5.4),gridspec_kw=dict(width_ratios=[1.04,1.]))
fig.subplots_adjust(left=.075,right=.96,top=.705,bottom=.18,wspace=.25)
fig.text(.043,.91,"One peak is enough to challenge a shared classical record",weight="bold",size=16.6)
fig.text(.043,.82,"The clock separates the two readings. The waveform can stay continuous through the first deadline.",color=gray)
col=lambda r,k:np.array([float(t[k]) for t in r])
r=read("onepeak-wave")
t=col(r,"time")
a.axhline(0,color=gray,lw=.6)
for z in (0,1):
    a.axvline(z,color=gray,lw=1,ls="--")
a.plot(t,col(r,"q"),color=blue,lw=2.5,label="Action coordinate")
a.plot(t,col(r,"field"),color=orange,lw=2.25,label="Signed field")
a.set(xlim=(-1.3,2.65),ylim=(-1.12,1.82),xlabel="Time in pulse units",ylabel="Template value in normalized units")
a.set_title("One input, two deadlines",size=12,pad=13)
a.text(-.13,1.56,"Early",ha="right",color=gray,size=10)
a.text(1.1,1.56,"Late",color=gray,size=10)
a.legend(frameon=False,fontsize=9.8,loc="lower left")
v=read("onepeak-joint")[0]
p=float(v["quantum_threshold"])
q=float(v["classical_lower"])
b.set(xlim=(.964,1.006),ylim=(-.35,1.84),xlabel="Smaller normalized response",yticks=[])
b.set_title("Predictions including the error allowance",size=12,pad=13)
b.axvspan(p,q,alpha=.085,color=green)
b.plot([.964,p],[1.2,1.2],lw=13,color=blue,solid_capstyle="butt")
b.text(.964,1.42,"One causal quantum record",size=10.7,color=blue,weight="bold")
b.text(p-.0003,.932,f"At most {p:.2%}",size=10.5,color=blue,ha="right")
b.plot([q,float(v["classical_finite"])+.007],[.27,.27],lw=13,color=orange,solid_capstyle="butt")
b.text(.964,.49,"Classical joint record with finite weights",size=10.5,color=orange,weight="bold")
b.text(q,-.05,f"At least {q:.2%}",size=10.5,color=orange)
b.spines["left"].set_visible(False)
b.xaxis.set_major_formatter(PercentFormatter(1,1))
b.set_xticks([.965,.975,.985,.995,1.005])
fig.savefig(ROOT/"onepeak.png",dpi=180)
