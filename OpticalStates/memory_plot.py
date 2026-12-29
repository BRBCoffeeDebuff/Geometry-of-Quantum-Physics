"""38F. Identical fields in the gate can hide a past pulse."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT,read,style,blue,orange,gray,green
from memory import earlier

style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,4.7),layout="constrained")
d=read("memory-pulse")[0]
f=2/np.sqrt(float(d["unit_drive_action"]))
a.axvspan(0,1,color="#e0edf6")
a.plot([-2.3,-2,-2,-1,-1,0,0,1.2],f*np.array([0,0,1,1,-1,-1,0,0]),lw=2,c=gray)
t=np.linspace(-2,0,1201)
q=2*f/np.sqrt(np.pi)*(np.sqrt(t+2)-2*np.sqrt(np.maximum(0,t+1)))
a.plot(t,q,color=orange,lw=2.4)
x=np.linspace(0,1.2,1201)
a.plot(x,f*earlier(x),color=orange,lw=2.4)
a.text(-.82,2.18,"History",color=orange)
a.text(-1.86,-1.84,"Drive",color=gray)
a.text(.5,1.5,"Observation\nwindow",ha="center",color=blue)
a.set(xlim=(-2.3,1.2),ylim=(-2.6,3.2),xlabel="Time in gate durations",ylabel="Signed value in calibrated units")
a.set_title("The drive ends before we look",loc="left",pad=12)
d=read("memory-data")
x,u,v=[np.array([float(r[k]) for r in d]) for k in ("length","arch_squared","odd_squared")]
b.loglog(x,u,c=blue,lw=2.3,marker="o",ms=4)
b.loglog(x,v,c=green,lw=2.3,marker="o",ms=4)
b.loglog(x,5/(24*x),c=blue,lw=1,ls="--")
b.loglog(x,7/(2560*x**3),c=green,lw=1,ls="--")
b.text(2,2.7e-1,"Arch",color=blue)
b.text(14,1.2e-5,"Balanced template",color=green)
b.text(1.7,1e-10,"Dashed lines give the long-memory limits",color=gray,fontsize=9)
b.set(xlabel="Total recorded length in gate durations",ylabel="Best squared error in a signed match",
      ylim=(1e-12,2))
b.set_title("Which templates remember the past?",loc="left",pad=12)
fig.savefig(ROOT/"memory.png",dpi=180)
