"""Plots only the saved control and photon table."""
import csv
from pathlib import Path
from matplotlib import pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parent


def table(name):
    with (ROOT/f"source-{name}.csv").open() as f:
        return list(csv.DictReader(f))


ink="#17334a"
teal="#08796d"
rust="#bf4b20"
blue="#4657a6"
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":"#9caebb"})
fig,aa=plt.subplots(1,3,figsize=(14.5,5.25))
fig.subplots_adjust(top=.73,left=.055,bottom=.228,right=.985,wspace=.29)
fig.text(.05,.91,"How much of a pulse can a resonator hold by a deadline?",weight="bold",fontsize=19)
fig.text(.05,.835,"Two identical lines, equal drives, one unit of incoming energy. The deadline is at time 1. A correction after time 1 still costs energy.",fontsize=11.7)
for ax,title in zip(aa,["1   Balance the voltage area","2   Count the entire pulse","3   Look for missing photons"]):
    ax.set_title(title,pad=12,loc="left",weight="bold",fontsize=13)
ax=aa[0]
p=table("pulses")
cols=[rust,teal,blue]
ax.axhline(0,lw=.7,color=ink)
ax.axvspan(1,2,color="#eff2fa")
for case,c,label in zip(("by_T","by_2T","free"),cols,("Balanced by 1","Balanced by 2","Unrestricted")):
    sub=[r for r in p if r["rule"]==case]
    ax.plot([float(r["t"]) for r in sub],[float(r["u"]) for r in sub],lw=2.3,color=c,label=label)
ax.set(xlabel="Time in inverse resonance units",ylabel="Normalized voltage",xlim=(0,2),ylim=(-1.98,2.15))
ax.legend(loc="upper right",frameon=False,fontsize=9.5)
ax=aa[1]
d=table("loading")
z=[100*float(d[i]["maximum"]) for i in [1,2,0]]
bars=ax.bar(range(3),z,.64,color=cols)
ax.bar_label(bars,labels=[f"{v:.2f}%" for v in z],padding=4,weight="bold")
ax.set(ylim=(0,92),xticks=range(3),xticklabels=["By 1","By 2","Unrestricted"],ylabel="Stored at time 1  (%)",xlabel="Area constraint")
ax=aa[2]
cost=table("cost")
cut=[r for r in table("infrared") if float(r["low_edge"])==.01]
for data,key,color,label,mark in [(cost,"mean_number",teal,"All frequencies","o"),(cut,"recorded",rust,"Above 0.01 only","s"),
                                   (cost,"lower",blue,"Proved lower bound",None)]:
    ax.semilogx([float(r["delta"]) for r in data],[float(r[key]) for r in data],
                color=color,lw=2.2,marker=mark,label=label,ls="--" if not mark else "-")
ax.invert_xaxis()
ax.set(xlabel="Relative shortfall from unrestricted limit",ylabel="Mean incident photon number",ylim=(-.13,5))
ax.legend(loc="upper left",frameon=False,fontsize=9.6)
fig.text(.05,.04,"Right panel uses a progressively longer correction, with total energy equal to one photon at resonance. The slowest oscillations evade a fixed passband.",fontsize=10.8)
fig.savefig(ROOT/"source.png",dpi=170)
