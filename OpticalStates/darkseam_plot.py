import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import read,style,blue,orange,green,gray,ROOT

style(plt)
fig,axes=plt.subplots(1,2,figsize=(11.9,4.4),layout="constrained")
r=read("darkseam-angle")
a=[z for z in r if z["cap"]=="inf"]
x=[float(v["degrees"]) for v in a]
axes[0].plot(x,[float(t["ideal"]) for t in a],label="Ordinary interference",color=blue,lw=2.5)
for cap,c,label in [("1.0",gray,"Constant total"),("3.0",green,"Up to threefold total"),("inf",orange,"Unrestricted total")]:
    a=[z for z in r if z["cap"]==cap]
    for ax,key in zip(axes,["best","signed_error"]):
        ax.plot(x,[float(t[key]) for t in a],label=label,color=c)
p=read("darkseam-test")
axes[0].scatter([float(a["angle_deg"]) for a in p],[float(a["ideal"]) for a in p],color=blue,s=30,zorder=5)
for ax in axes:
    ax.set(xlim=(-2,92),xticks=[0,15,30,45,60,75,90],xlabel="Preparation angle (degrees)")
axes[0].set(title="Can positive weights make a dark port?",ylabel="Fraction at the difference output",ylim=(-.03,.65))
axes[0].legend(frameon=False,fontsize=8.5,loc="upper center")
axes[1].axhline(0,ls=":",color=blue,lw=1.2)
axes[1].set(title="Best possible errors across the angle scan",ylabel="Prediction minus interference",ylim=(-.29,.29))
for y in [-.10355339,.10355339]:
    axes[1].axhline(y,color=orange,lw=1,ls="--",alpha=.6)
fig.savefig(ROOT/"darkseam.png",dpi=180)
