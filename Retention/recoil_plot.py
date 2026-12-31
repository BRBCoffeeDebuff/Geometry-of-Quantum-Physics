"""Plot the predicted recoil angle and the classical continuous-action counterexample."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT, read, style, green, gray, orange, blue

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,5.85))
fig.subplots_adjust(left=.086,right=.969,bottom=.22,top=.723,wspace=.28)
fig.text(.042,.916,"The angles constrain a ratio. What sets the size of a transfer?",size=16,weight="bold")
fig.text(.042,.834,"Left, a collision with one free target. Right, four classical modes using the same phase vectors as the circled collision.",color=gray)
data = read("recoil-data")
t = np.linspace(.01,179.99,400)
for x, color in ((.2,blue),(.35,orange),(.61,green)):
    q = [r for r in data if float(r["x"])==x and r["phi_degrees"]]
    a.plot(t,np.rad2deg(np.arctan(1/((1+x)*np.tan(np.deg2rad(t)/2)))),color=color,lw=1.8,label=f"{x:.2f}")
    a.scatter([float(r["degrees"]) for r in q],[float(r["phi_degrees"]) for r in q],color=color,s=19,clip_on=False)
a.scatter(90,36.52885536699,s=103,ec=orange,fc="none",lw=1.6)
a.legend(title="Incident energy / rest energy",frameon=False,fontsize=9.5,title_fontsize=9.5,loc="upper right",ncols=3,columnspacing=.75,handlelength=1.3)
a.set(xlim=(0,180),ylim=(0,90),xticks=range(0,181,30),yticks=range(0,91,15),
      xlabel="Light deflection (degrees)",ylabel="Target recoil angle (degrees)")
a.set_title("Two angles determine the incident energy ratio",size=11.7,weight="bold",loc="left",pad=12)
rows = read("recoil-modes")
u,q,s = [np.array([float(r[k]) for r in rows]) for k in ("seed","analytic","transfer")]
b.plot(u,q,color=green,lw=2.6,label="Exact evolution")
b.plot(u[::5],s[::5],"o",color=blue,mfc="white",mew=1.5,ms=5,label="Numerical solution",clip_on=False)
b.set(xlim=(0,1),ylim=(0,.66),xlabel="Initial action fraction in each receiving mode",
      ylabel="Action gained by each receiving mode")
b.set_title("Equal exchanges can vary continuously",size=11.7,weight="bold",loc="left",pad=12)
b.legend(frameon=False,loc="upper right",fontsize=9.7)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.18)
fig.text(.042,.05,"The four modes exchange action for the same duration in every run. These are two mathematical models. Neither panel shows measured events.",color=gray,size=9.55)
fig.savefig(ROOT/"recoil.png",dpi=180)
