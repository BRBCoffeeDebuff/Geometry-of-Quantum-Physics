"""A three-receiver calibration and a held-out reversal."""
import csv
from math import pi
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from regions import ROOT
from choice import S, R, DET, DARK

ink,green,blue,orange,gray="#142f45","#007460","#3a5e9f","#b14820","#536b7d"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.8,5.95),gridspec_kw={"width_ratios":[.87,1.23,.84]})
fig.subplots_adjust(left=.044,right=.967,bottom=.24,top=.705,wspace=.38)
fig.text(.043,.905,"Could one receiver already hold a classical record?",size=21,weight="bold")
fig.text(.045,.828,"Calibrate three receivers on separate trials. Then try to undo the transfer and recover the original phase.",size=12.4,color=gray)
ax.set_title("1    Probe opposite directions",loc="left",size=12,weight="bold",pad=16)
ax.set_aspect("equal")
ax.axis("off")
t = np.linspace(0,2*pi,256)
ax.plot(np.sin(t),np.cos(t),color="#abcdce",lw=1.3)
for theta,l in zip([0,2*pi/3,-2*pi/3],"ABC"):
    u = np.array([np.sin(theta),np.cos(theta)])
    ax.annotate("",xy=u,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=blue,lw=2.5,mutation_scale=14))
    ax.plot([0,-u[0]],[0,-u[1]],lw=1.4,ls=":",color=orange)
    ax.scatter(*(-u),color=orange,s=52,zorder=5)
    ax.text(*(u*1.17),l,color=blue,weight="bold",size=12,ha="center",va="center")
ax.set(xlim=(-1.28,1.28),ylim=(-1.28,1.28))
ax.text(0,-1.24,"Calibration inputs",color=orange,ha="center",size=10.4)
bx.set_title("2    Bound the recovered contrast",loc="left",size=12,weight="bold",pad=16)
x=np.linspace(0,1,401)
a=1-S+S*np.sqrt(1-x*x)
b=1-S+S*(np.sqrt(1-x*x)+2*np.sqrt(1-x*x/4))/3
bx.plot(x,b,color=gray,lw=2,ls="--")
bx.fill_between(x,0,a,color="#f8e4db")
bx.plot(x,a,color=orange,lw=2.4)
bx.axhline(DET*(1-DARK),color=green,lw=2.4)
bx.text(.02,.712,"Reversible storage",color=green,weight="bold",size=10)
bx.text(.02,.4,"Allowed with a record",color=orange,weight="bold",size=10)
bx.annotate("One probe axis",xy=(.54,.93),xytext=(.04,1.07),fontsize=9.5,
            arrowprops=dict(arrowstyle="->",color=gray,lw=1),color=gray)
bx.plot([R,R],[0,1],ls=":",color=ink,lw=1.4)
bx.scatter([R,R],[1-S+S*np.sqrt(1-R*R),DET*(1-DARK)],c=[orange,green],s=42,zorder=4)
bx.set(xlim=(0,1.02),ylim=(0,1.15),xlabel="Receiver selectivity",yticks=np.arange(6)/5)
bx.yaxis.set_major_formatter(PercentFormatter(1))
cx.set_title("3    Test the simulation",loc="left",size=12,weight="bold",pad=16)
with (ROOT/"choice-decision.csv").open() as f:
    data = list(csv.DictReader(f))
for j,(label,col,field) in enumerate([("Record\nceiling",orange,"ceiling"),("Recovery\nfloor",green,"contrast_lower")]):
    val = float(data[1][field])
    cx.bar([j],[val],width=.59,color=col)
    cx.text(j,val+.036,f"{val:.1%}",size=13,ha="center",weight="bold",color=col)
cx.set(ylim=(0,1.15),xticks=[0,1],xticklabels=["Record\nceiling","Recovery\nfloor"],xlim=(-.61,1.61),yticks=np.arange(6)/5)
cx.yaxis.set_major_formatter(PercentFormatter(1))
for p in (bx,cx):
    p.grid(axis="y",color="#c6d3dd",lw=.6)
    p.set_axisbelow(True)
fig.text(.045,.088,"At the dotted line, the simulated recovery exceeds the record ceiling even with statistical and calibration allowances.",size=11)
fig.text(.045,.043,"The plane shows state directions. All launches count, including the 10% bypass. Bars use simultaneous 99% intervals for six rates.",size=10.5,color=gray)
fig.savefig(ROOT/"choice.png",dpi=165)
