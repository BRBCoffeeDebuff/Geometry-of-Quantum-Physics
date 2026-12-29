"""What inversion misses and an exchanged wave transition detects."""
from common import read, ROOT, style, blue, orange, green, gray
import matplotlib.pyplot as plt
import numpy as np

style(plt)
fig,axes=plt.subplots(1,3,figsize=(13,4.85))
fig.subplots_adjust(left=.067,right=.976,bottom=.22,top=.724,wspace=.36)
fig.text(.03,.904,"A perfect return can hide different pulses",weight="bold",fontsize=19)
fig.text(.031,.821,"All models in A and B undo the stretch exactly on their available inputs. C adds fresh noise between the two operations.",fontsize=11,color=gray)
s=read("reverse-sweep")
def xs(k):
    return np.array([float(r[k]) for r in s])
a=axes[0]
for k,c,l in [("reverse",orange,"Probe before reverse"),("forward",blue,"Probe after forward")]:
    a.plot(xs("a"),xs(k),lw=2.4,color=c,label=l)
a.scatter([1],[xs("forward")[-1]],s=50,color=green,zorder=3)
a.set(xlabel="Transmission in the model",ylabel="Quiet probability at offset 1",ylim=(.3,.99))
a.legend(frameon=False,loc="upper right",fontsize=10)
a.set_title("A   Exchange the probe",loc="left",pad=11,weight="bold")
a=axes[1]
a.plot(xs("a"),xs("jitter"),lw=2.5,color=green)
a.axhline(.4,ls="--",color=gray)
a.axhline(1/np.sqrt(8.5),ls=":",color=orange)
a.text(.035,.4025,"Ideal stretched pulse",color=gray,fontsize=10)
a.text(.22,.335,"Ordinary wave ceiling",color=orange,fontsize=10)
a.set(xlabel="Transmission in the model",ylabel="Quiet rate with random shifts",ylim=(.326,.414))
a.set_title("B   Predict a separate test",loc="left",pad=11,weight="bold")
a=axes[2]
t=read("reverse-noise")[1:]
for k,c,l,base in [("return_quiet",blue,"Return",1.),("jitter",green,"Random shifts",.4)]:
    a.loglog([float(r["sigma"]) for r in t],[base-float(r[k]) for r in t],"o-",color=c,label=l)
a.set(xlabel="Added noise per coordinate (SD)",ylabel="Drop in quiet probability")
a.legend(frameon=False,loc="upper left",fontsize=10)
a.set_title("C   Break the return",loc="left",pad=11,weight="bold")
fig.text(.031,.037,"Gain 2. Transmission labels a family of accessible preparations. Reversing loss on arbitrary optical states is outside this model.",color=gray,fontsize=10)
fig.savefig(ROOT/"reverse.png",dpi=180)
