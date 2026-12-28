"""Display the passive exterior and the independently measured interior."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from common import style, read, blue, orange, green, gray, ink, ROOT

style(plt)
fig = plt.figure(figsize=(11.8,6.35))
fig.text(.047,.925,"Same incoming pulse, same exterior, opposite recipients",weight="bold",fontsize=16.5)
fig.text(.047,.863,"Gravity outside tracks the total. The two layers can divide that total in very different ways.",color=gray)
scan = read("shell-scan")
a = fig.add_axes([.365,.236,.25,.468])
b = fig.add_axes([.704,.236,.25,.468])
for j,(alpha,label,color) in enumerate(((1,"Outer capture",blue),(0,"Inner capture",orange))):
    c = fig.add_axes([.03,.499-j*.316,.151,.287])
    c.set_aspect("equal")
    c.axis("off")
    c.set(xlim=(-1.6,1.6),ylim=(-1.6,1.6))
    for r,active in ((1.,alpha==1),(.6,alpha==0)):
        c.add_patch(Circle((0,0),r,ec=color if active else "#afc0c7",fc="none",
                           lw=4.8 if active else 1.8))
    for angle in np.arange(8)*np.pi/4:
        v = np.array([np.cos(angle),np.sin(angle)])
        c.annotate("",xy=v*(.65+.4*alpha),xytext=1.55*v,
                   arrowprops=dict(arrowstyle="-|>",color=ink,lw=1.1,shrinkA=0,shrinkB=0))
    fig.text(.193,.66-.316*j,label,color=color,weight="bold",fontsize=11)
    fig.text(.193,.612-.316*j,"Core clock ratio",color=gray,fontsize=9.4)
    t = [r for r in scan if int(float(r["outer_fraction"])) == alpha and
         r["outer_fraction"] == str(alpha)] if False else [r for r in scan if r["outer_fraction"] == str(alpha)]
    v,m,e = [np.array([float(r[k]) for r in t]) for k in ("v","m","E")]
    fig.text(.193,.567-.316*j,f'{float(t[-1]["c"])/float(t[-1]["b"]):.5f}',color=color,fontsize=12)
    if j == 0:
        a.plot(v,m,lw=3.1,color=green)
    b.plot(v,e-e[0],color=color,lw=2.75)
a.set_title("Seen from outside",loc="left",pad=14,size=12,weight="bold")
b.set_title("Kept by the outer layer",loc="left",pad=14,size=12,weight="bold")
a.text(18,.922,"Both cases",color=green,size=10)
a.set(ylim=(.89,1.03),yticks=[.9,.93,.96,.99,1.02],ylabel="Exterior mass parameter")
b.set(ylim=(-.008,.145),yticks=[0,.03,.06,.09,.12],ylabel="Local energy gain")
for ax in (a,b):
    ax.set(xlabel="Incoming pulse time",xlim=(0,40))
    ax.grid(axis="y",alpha=.2)
fig.text(.047,.052,"Units use G = c = 1. The extra clock compares the center with the outer layer after the pulse. Its signal must cross the interior.",
         fontsize=9.8,color=gray)
fig.savefig(ROOT/"shell.png",dpi=180)
