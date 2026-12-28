"""Three meters agree on average, then fail different checks."""
from math import exp
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from regions import ROOT
from energy import compare
import csv

ink,green,blue,orange,gray="#162f48","#017462","#3b5fa0","#b44b24","#556a7a"
plt.rcParams.update({"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
                     "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                     "axes.labelcolor":ink,"axes.edgecolor":ink})
fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(14.4,5.95),gridspec_kw={"width_ratios":[1.08,1.,1.]})
fig.subplots_adjust(left=.064,right=.976,bottom=.23,top=.70,wspace=.33)
fig.text(.048,.897,"Three meters agree on mean energy. Which one gives a fixed amount?",size=20,weight="bold")
fig.text(.049,.827,"One high step has mean energy 2 in all three models. Only the sharp meter always returns exactly 2.",size=12.5,color=gray)
x = np.linspace(0,9,402)
ax.plot(x,1-(1+x)*np.exp(-x),color=blue,lw=2.8,label="Two independent shares")
ax.plot(x,1-np.exp(-x/2),color=orange,lw=2.8,label="One doubled share")
ax.plot([0,2,2,9],[0,0,1,1],color=green,lw=2.8,label="Sharp reading")
ax.legend(loc="lower right",fontsize=9,frameon=False,borderpad=.05)
ax.set(xlim=(0,8),ylim=(-.035,1.045),xlabel="Energy threshold in reference units",ylabel="Fraction at or below threshold")
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.set_title("One high step",pad=14,loc="left",weight="bold")
with (ROOT/"energy-tests.csv").open() as f:
    row = next(csv.DictReader(f))
for i,(panel,label,metric,field) in enumerate([
        (bx,"Double the energy scale","scale_difference","scale"),
        (cx,"Convert high to low","conversion_difference","closed")]):
    panel.set_title(label,pad=14,loc="left",weight="bold")
    for m,c,style in [("gamma",blue,"-"),("scaled",orange,"-"),("sharp",green,"--")]:
        y = [compare(m,float(mu))[metric] for mu in np.linspace(.025,4,141)]
        panel.plot(np.linspace(.025,4,141),y,color=c,lw=2.9 if m!="sharp" else 1.8,ls=style)
    panel.errorbar(1.,float(row[field]),yerr=float(row["radius_difference"]),
                   fmt="o",capsize=4,color=ink,ms=5,elinewidth=1.4,zorder=6)
    panel.set(xlim=(0,4),ylim=(-.014,.055),xlabel="Pulse strength  μ",xticks=range(5))
    panel.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    panel.text(.97,.94 if i else .53,"Independent" if not i else "Doubled share",
               color=blue if not i else orange,transform=panel.transAxes,ha="right",size=10,weight="bold")
    panel.text(.97,.12,"Both others pass",transform=panel.transAxes,ha="right",size=9.5,color=gray)
    panel.set_ylabel("Difference of mean scores" if not i else "")
for a in (ax,bx,cx):
    a.grid(axis="y",color="#ccd8e2",lw=.6,zorder=-2)
    a.set_axisbelow(True)
fig.text(.049,.083,"Scores run from 0 to 1. Dots and bars show the simulated independent-share meter and simultaneous 99% limits with a bias allowance.",size=10.7)
fig.text(.049,.039,"Each pulse comparison uses the same mean clock count at its input. The converter changes half of all single high steps.",size=10.7,color=gray)
fig.savefig(ROOT/"energy.png",dpi=165)
