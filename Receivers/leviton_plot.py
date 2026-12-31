"""Compare the drive and the filled-edge response."""
import numpy as np
from common import ROOT,read,style,blue,green,gray,orange,ink
from leviton import voltage,trajectory
import matplotlib.pyplot as plt

style(plt)
fig,axes=plt.subplots(1,3,figsize=(12.7,4.25),gridspec_kw={"width_ratios":[1.17,1,1]})
fig.subplots_adjust(left=.057,right=.981,top=.74,bottom=.22,wspace=.34)
fig.text(.058,.902,"One turn and the same heat can hide an extra pair",weight="bold",fontsize=17)
fig.text(.058,.825,"A filled electronic edge  •  mean energy 1.0625 ℏΩ in each case  •  ideal discrete spectrum",color=gray)
t=np.linspace(-np.pi,np.pi,501)
rows=read("leviton-data")
ax=axes[0]
ax.axhline(1,ls="--",lw=1,color=gray)
for j,(drive,color) in enumerate((("A",blue),("B",orange))):
    ax.plot(t/(2*np.pi),voltage(t,.6,0,drive),lw=2.5,c=color,label=drive)
    side=axes[j+1]
    _,s=trajectory(.6,0,drive,1024)
    k=np.arange(-70,71)
    for direction in (0,1):
        for c in np.arange(-.9,.901,.15):
            x=np.linspace(-np.sqrt(1-c*c),np.sqrt(1-c*c),401)
            z=x+1j*c if direction==0 else c+1j*x
            image=(abs(z[:,None])**abs(k)*np.exp(1j*np.angle(z[:,None])*k)) @ s[k]
            side.plot(image.real,image.imag,lw=.97,color=color,alpha=.85)
    side.plot(np.cos(t),np.sin(t),color=ink,lw=1.15)
    side.set_aspect("equal")
    side.set_axis_off()
    side.set_title(drive+"   •   "+("Clean" if not j else "With extra pairs"),color=color,weight="bold")
    side.text(.5,-.11,"Hole probability  "+format(float(rows[j]["holes"]),".2%"),ha="center",
              transform=side.transAxes,color=color,weight="bold")
ax.set(xlabel="Time in periods",ylabel="Voltage  (ℏΩ / e)",xlim=(-.5,.5),ylim=(-2.25,4.4))
ax.set_xticks([-.5,0,.5])
ax.legend(frameon=False,ncol=2,loc="upper left",handlelength=1,columnspacing=.75)
fig.text(.425,.049,"Same grid in each disk, warped by the harmonic extension of the phase.",color=gray,fontsize=10)
fig.savefig(ROOT/"leviton.png",dpi=180)
