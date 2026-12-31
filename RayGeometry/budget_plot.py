"""Boundary history, its harmonic extension and matched probability."""
import matplotlib.pyplot as plt
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
from matplotlib.colors import LinearSegmentedColormap,TwoSlopeNorm
style(plt)
fig=plt.figure(figsize=(12.2,5.4))
grid=fig.add_gridspec(2,2,height_ratios=[1,1.5],width_ratios=[1.1,1],
                      left=.085,right=.975,top=.79,bottom=.145,wspace=.31,hspace=.15)
a=fig.add_subplot(grid[0,0])
b=fig.add_subplot(grid[1,0])
c=fig.add_subplot(grid[:,1])
fig.text(.047,.92,"How much does shifting a pulse change its state?",weight="bold",fontsize=17)
t=np.linspace(-4,4,800)
v=lambda t:2/np.sqrt(np.pi)*(1-t*t)/(1+t*t)**2
a.set_title("The same signed wave at two times",loc="left",fontsize=12,pad=13)
a.plot(t,v(t),color=blue,lw=2.1)
a.plot(t,v(t+1),color=green,lw=2,ls="--")
a.axhline(0,lw=.6,color=gray,alpha=.6)
a.set(xlim=(-4,4),xticks=[],ylabel="Field")
a.spines["bottom"].set_visible(False)
s,u=np.meshgrid(t,np.linspace(0,2.4,221))
def surface(s,u):
    return 2/np.sqrt(np.pi)*s/((1+u)**2+s**2)
Z=surface(s+1,u)-surface(s,u)
cmap=LinearSegmentedColormap.from_list("div",[blue,"#f8f9f3",orange])
b.pcolormesh(s,u,Z,cmap=cmap,shading="auto",norm=TwoSlopeNorm(0,vmin=-.22,vmax=1.))
b.contour(s,u,Z,colors=ink,levels=[-.1,0,.1,.25,.5,.75],linewidths=.65,alpha=.6)
b.set(xlabel="Time along the boundary",ylabel="Depth",xlim=(-4,4),ylim=(2.4,0))
b.text(.5,.075,"Harmonic sheet for the integrated difference",ha="center",transform=b.transAxes,
       fontsize=10,color=ink,bbox=dict(facecolor="white",edgecolor="none",alpha=.8,pad=3))
c.set_title("Project onto the original pulse state",loc="left",fontsize=12,pad=13)
delay=np.linspace(0,4,200)
prob=np.exp(-2+2*(4/(2+1j*delay)**2).real)
c.plot(delay,prob,color=blue,lw=2.4)
rows=[row for row in read("budget-depth") if float(row["U"])==32768.]
c.scatter([float(row["t"]) for row in rows],[float(row["prob"]) for row in rows],color=green,s=40,zorder=4)
c.annotate("35.35% at one time unit",xy=(1,.353455),xytext=(1.25,.59),color=green,arrowprops=dict(color=green,arrowstyle="->"))
c.set(xlabel="Time shift",ylabel="Match probability",xlim=(-.05,4),ylim=(0,1.035))
c.grid(axis="y",alpha=.13)
fig.savefig(ROOT/"budget.png",dpi=180)
