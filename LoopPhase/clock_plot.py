"""29B. Identical marginal records and a binary probe that sees their difference."""
import numpy as np
from matplotlib import pyplot as plt
from common import ROOT,read,style,ink,blue,green,orange,gray
from clock import clock_weights,instrument
style(plt)
fig=plt.figure(figsize=(13,6.3))
fig.text(.065,.90,"A meter can give the right histogram on the wrong trials",fontsize=19.4,weight="bold")
fig.text(.065,.823,"Both meters report the same counts over many launches. A clock probe compares each report with the wave that made it.",fontsize=11.7,color=gray)
gs=fig.add_gridspec(1,3,left=.072,right=.97,bottom=.277,top=.665,width_ratios=[1.,1.,1.36],wspace=.42)
rows={r["device"]:r for r in read("clock-data") if float(r["mu"])==1.}
p=clock_weights(1.)
for i,(label,key) in enumerate([("Correct assignments","exact"),("Independent redraw","same_marginal")]):
    ax=fig.add_subplot(gs[i])
    y,a=instrument(p,key)
    r=a*p
    ax.set_title(label,weight="bold",fontsize=13,pad=16)
    image=ax.imshow(r[:5,:5],origin="lower",vmin=0,vmax=.37,cmap="Blues")
    for j in range(5):
        for k in range(5):
            if r[j,k]>.004:
                ax.text(k,j,f"{100*r[j,k]:.1f}",ha="center",va="center",fontsize=10.6,
                        color="white" if r[j,k]>.24 else ink)
    ax.set_xlabel("Clock level")
    ax.set_ylabel("Meter label")
    ax.set_xticks(range(5))
    ax.set_yticks(range(5))
    ax.text(.5,-.348,f"Alarm rate   {100*float(rows[key]['alarm']):.2f}%",color=green if not i else orange,
            transform=ax.transAxes,ha="center",weight="bold",fontsize=12)
ax=fig.add_subplot(gs[2])
ax.set_title("One random probe angle",loc="left",weight="bold",fontsize=13,pad=16)
x=np.linspace(0,6,601)
ax.plot(x,.5*(1-np.sinc(x)),color=blue,lw=2.4)
ax.axhline(.5,color=gray,lw=1,ls=":")
ax.scatter(range(7),[0]+[.5]*6,color=orange,zorder=4)
ax.set_ylim(-.04,.75)
ax.set_xlim(-.12,6.13)
ax.set_xlabel("Absolute error in step units")
ax.set_ylabel("Alarm probability")
ax.text(2.12,.662,"½ at every wrong integer",ha="left",color=orange,weight="bold",fontsize=10)
fig.text(.065,.045,"Cells give percentages of all trials. Only levels 0–4 are shown. The phase is randomized before testing. Fractional errors follow the blue curve.",fontsize=10.8,color=gray)
fig.savefig(ROOT/"clock.png",dpi=165,facecolor="white")
