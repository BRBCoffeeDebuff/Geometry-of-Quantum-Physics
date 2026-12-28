"""Local mass and the phase of one transmitted electromagnetic mode."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,ink,blue,green,orange,gray
from light import wave, EPS

style(plt)
fig,(a,b) = plt.subplots(1,2,figsize=(11.8,5.72))
fig.subplots_adjust(left=.085,right=.957,bottom=.22,top=.735,wspace=.32)
fig.text(.04,.92,"Identical optical records can hide an energy transfer",weight="bold",size=16)
fig.text(.04,.84,"The interior changes between two fixed radii. The geometry at the surface stays the same.",color=gray)
for val,label,color in [(EPS,"Outward",orange),(-EPS,"Inward",blue),(0.,"No flow",gray)]:
    d = [r for r in read("light-flow") if float(r["alpha"])==val]
    t = np.array([float(r["t"]) for r in d])
    y = np.array([float(r["mass"]) for r in d])
    a.plot(t,100*(y/y[0]-1),lw=2.6,color=color)
    sign = -np.sign(val)
    a.text(7.4,.195*sign if sign else .035,label,ha="center",color=color,weight="bold",size=10)
a.set(xlim=(0,10),ylim=(-.34,.34),xlabel="Time during redistribution",ylabel="Change in enclosed mass (%)")
a.set_title("Inside the marked sphere",weight="bold",loc="left",size=12,pad=13)
t = np.linspace(0,2,251)
ref = wave(0.,1,12,2048)[0]
for val,label,color,sl in [(0.,"No flow",green,1),(EPS,"Outward",orange,10),(-EPS,"Inward",blue,10)]:
    y = (wave(val,1,12,2048)[0]*np.exp(-2j*np.pi*t)).real/abs(ref)
    if sl==1:
        b.plot(t,y,lw=2.8,color=color,label=label)
    else:
        b.plot(t[::sl],y[::sl],ls="none",marker="o" if val>0 else ".",mfc="white" if val>0 else color,
               color=color,ms=7 if val>0 else 4.5,label=label)
b.set(xlim=(0,2),ylim=(-1.13,1.57),xlabel="Time in periods of the probe",ylabel="Normalized field mode")
b.legend(loc="upper center",ncols=3,fontsize=9.4,frameon=False,columnspacing=.8,handletextpad=.3)
b.set_title("One optical mode after the change",weight="bold",loc="left",size=12,pad=13)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.19)
fig.text(.04,.046,"The wave calculation treats the light as a weak probe in transparent matter. A local accelerometer can distinguish the three cases.",size=9.8,color=gray)
fig.savefig(ROOT/"light.png",dpi=180)
