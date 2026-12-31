"""Two acceleration schedules with identical endpoints, radiation energy and memory."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, ink, blue, orange, gray
from memory import A, B, orbit, W

style(plt)
fig,(ax,bx) = plt.subplots(1,2,figsize=(11.4,5.15),gridspec_kw={"width_ratios":[1,1.08]})
fig.subplots_adjust(left=.08,right=.963,bottom=.18,top=.73,wspace=.35)
time = np.linspace(0,10,1001)
rows = read("memory-curve")
for label, case, col, level in (("A",A,blue,1),("B",B,orange,0)):
    ax.plot(time, orbit(time,case)[1],color=col,lw=2.6,label=label)
    for t in case:
        ax.plot([t+.02,t+.98],[-.041-.041*(1-level)]*2,color=col,lw=6,solid_capstyle="butt")
    ax.text(-.24,-.048-.041*(1-level),label,ha="right",color=col,weight="bold",fontsize=10)
    z = [r for r in rows if r["motion"]==label and r["brake"]=="0"]
    bx.plot([float(r["nu"]) for r in z], [float(r["power"])/.16 for r in z],color=col,lw=2,label="Motion "+label)
ax.set(xlim=(-.65,10.2),ylim=(-.106,.45),ylabel="Speed as a fraction of c",xlabel="Source time in ticks",yticks=np.arange(5)/10)
ax.set_title("Change only the waits",weight="bold",fontsize=12,loc="left",pad=11)
ax.text(.28,.39,"Each bar is one push",color=gray,fontsize=10)
bx.set(xlim=(-.055,5),ylim=(-.046,1.045),ylabel="Spectral energy / low-frequency limit",
       xlabel="Angular frequency × tick duration")
bx.set_title("Look from the side",loc="left",weight="bold",fontsize=12,pad=11)
bx.axvline(W,ls=":",color=gray,lw=1)
bx.scatter([W,W],[0,4/np.pi**2],color=[blue,orange],s=44,zorder=3)
bx.annotate("40.5%",xy=(W,4/np.pi**2),xytext=(1.83,.62),color=orange,
            arrowprops={"arrowstyle":"->","color":orange},weight="bold")
bx.annotate("Zero",xy=(W,0),xytext=(W+.32,.17),color=blue,weight="bold",fontsize=10, arrowprops={"arrowstyle":"->","color":blue})
bx.legend(frameon=False,fontsize=10)
fig.text(.032,.92,"Same electric kick, different colors",fontsize=19,weight="bold")
fig.text(.032,.834,"Both charges end at the same position and speed. Even the energy radiated in each direction agrees.",color=gray)
fig.savefig(ROOT/"memory.png",dpi=180)
