"""44V. The chord rule at two fixed sets of routing frequencies."""
import matplotlib.pyplot as plt
import numpy as np
from common import read,style,blue,orange,gray,green,ink,ROOT
style(plt)
fig,axes=plt.subplots(2,2,figsize=(11,7.2),gridspec_kw={"width_ratios":[.78,2.15]})
data=read("fastring-data")
colors=[blue,orange,green]
point=np.exp(1j*np.pi/3)
for row,(tag,title,total,phases) in enumerate([
    ("regular3","Free settings",3.,[0,120,240]),("irregular","Fixed uneven settings",3.23009,[0,80,236])]):
    a,b=axes[row]
    sel=[r for r in data if r["case"]==tag]
    r=next(x for x in sel if x["deg"]=="60")
    angle=np.linspace(0,2*np.pi,400)
    a.plot(np.cos(angle),np.sin(angle),color=gray,alpha=.6)
    for j,(t,c) in enumerate(zip(phases,colors)):
        w=np.exp(1j*np.radians(t))
        a.plot([w.real,point.real],[w.imag,point.imag],color=c,lw=1.8)
        a.scatter(w.real,w.imag,color=c,s=64,zorder=5)
        a.text(1.19*w.real,1.19*w.imag,f"{t}°",color=c,ha="center",va="center",fontsize=10)
        b.plot([float(x["deg"]) for x in sel],[float(x[f"p{j}"]) for x in sel],
               color=c,lw=2.15,label=f"{100*float(r[f'p{j}']):.2f}%")
    a.scatter(point.real,point.imag,marker="*",s=145,color=ink,zorder=6)
    a.text(point.real+.12,point.imag+.16,"60°",color=ink,fontsize=10)
    a.axis("off")
    a.set(aspect="equal",xlim=(-1.3,1.43),ylim=(-1.25,1.25))
    a.set_title(title,loc="center",weight="bold",fontsize=11)
    b.axvline(60,ls="--",lw=1.15,color=gray)
    b.set(xlim=(0,360),ylim=(-.025,1.03),ylabel="Fraction of power",xticks=np.arange(0,361,60))
    if row:
        b.set_xlabel("Phase per delay step (degrees)")
    b.set_title(f"Minimum total delay    {total:.3f} steps",weight="bold",loc="left",fontsize=12)
    b.legend(frameon=False,loc="center left",bbox_to_anchor=(1.01,.5),title="At 60°",fontsize=10)
    b.grid(alpha=.13)
fig.tight_layout(pad=1.4,h_pad=1.6)
fig.savefig(ROOT/"fastring.png",dpi=180)
