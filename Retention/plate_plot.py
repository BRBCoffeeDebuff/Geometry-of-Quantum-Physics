"""Show what happens when the setting stops following the wait."""
import matplotlib.pyplot as plt
import numpy as np
from common import style, read, blue, orange, gray, ROOT

style(plt)
r = read("plate-time")
x = np.array([int(u["wait"]) for u in r])/2
s, e, m = [np.array([float(u[k]) for u in r]) for k in ("stationary", "external", "matched_label")]
fig,(a,b) = plt.subplots(1, 2, figsize=(11.6,5.5))
fig.subplots_adjust(top=.73,bottom=.216,left=.073,right=.961,wspace=.19)
for ax in (a,b):
    ax.plot(x,e,color=blue,lw=2.4,label="Timed exchange")
    ax.grid(axis="y",alpha=.18)
    ax.set(xlim=(-.7,50),ylim=(-.055,1.1),xlabel="Actual clock difference in optical periods")
a.plot(x[::3],m[::3],ls="none",marker="o",mfc="white",mew=1.4,ms=5.5,
       color=orange,label="Stationary reader")
a.set_title("Change the label with the wait",weight="bold",size=12,loc="left",pad=13)
a.legend(frameon=False,loc="upper left",fontsize=10)
a.set_ylabel("Alarm probability")
b.set_title("Leave the label set to 33½ periods",weight="bold",size=12,loc="left",pad=13)
b.plot(x,s,color=orange,lw=2.5)
b.annotate("",xy=(1,.02),xytext=(1,.98),arrowprops=dict(arrowstyle="<->",color=gray,lw=1.6))
b.text(2.3,.69,"At zero wait",color=gray,weight="bold")
b.text(2.3,.59,"they diverge",color=gray)
b.text(42.3,.87,"Reader",color=orange,weight="bold",ha="left")
b.scatter(x[67],e[67],color=blue,s=32,zorder=5)
fig.text(.041,.912,"A clock reading without a wait",weight="bold",size=16)
fig.text(.041,.827,"For a 1.5% shortage, a fixed phase shift can imitate an elapsed time. Vary the wait independently to tell them apart.",color=gray)
fig.text(.041,.045,"Both calculations include an energy exchange. Only the timed one uses the free wait to produce the measured phase.",color=gray,fontsize=10)
fig.savefig(ROOT/"plate.png",dpi=180)
