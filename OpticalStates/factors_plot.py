"""Distinguish the four-row match from its contamination and the analytic obstruction."""
import numpy as np
import matplotlib.pyplot as plt
from common import ROOT, read, style, ink, gray, orange, blue, green

style(plt)
fig,ax = plt.subplots(1,3,figsize=(13,4.9))
fig.subplots_adjust(left=.068,right=.976,bottom=.22,top=.73,wspace=.40)
fig.text(.034,.91,"An exact match can fail outside its calibration range",weight="bold",fontsize=19)
fig.text(.035,.828,"Ordinary reference waves and one unknown two-mode signal    /    36P",color=gray,fontsize=12)
a = ax[0]
t = [r for r in read("factors-data") if float(r["a_re"])==1 and float(r['weight'])>1e-12]
w = np.array([float(r["weight"]) for r in t])
t = sorted(t,key=lambda r: int(r["degree"]))
a.bar(np.arange(5),[float(r["weight"])/w.sum() for r in t],
      color=[blue,blue,orange,orange,orange])
a.set_xticks(np.arange(5),["("+r["nx"]+","+r["ny"]+")" for r in t])
a.set(ylabel="Fraction of test norm squared",xlabel="Occupations of the two modes",ylim=(0,.54))
a.text(2.80,.245,"1/9 outside\nthe cutoff",ha="center",color=orange)
a.axvline(1.5,ls=":",color=gray)
a.set_title("A   Four-row test",loc="left",weight="bold",pad=10)
a=ax[1]
t = [r for r in read("factors-taps") if int(r["cut"])==20]
for k,col,name in [("plus",blue,"Plus"),("minus",orange,"Minus")]:
    a.loglog([float(r["tap"]) for r in t],[float(r["raw_"+k]) for r in t],
             "o-",label=name,color=col)
a.legend(frameon=False,loc="lower right")
a.set(xlabel="Power sent to each tap",ylabel="Accepted launches / all launches")
a.set_title("B   Cost of weak taps",loc="left",weight="bold",pad=10)
a=ax[2]
t=read("factors-tail")
for k,col,name in [("full",green,"Full response"),("cut",orange,"Stop at two")]:
    a.semilogx([float(r["eps"]) for r in t],[float(r[k+"_numerator"]) for r in t],
               lw=2,label=name,color=col)
a.set_yscale("symlog",linthresh=.025)
a.set_yticks([-.02,0,.1,1,10,1000],["−.02","0",".1","1","10","1,000"])
a.set_ylim(-.033,6e3)
a.axhline(0,color=gray,ls=":")
a.legend(frameon=False,fontsize=10,loc=(.015,.32))
a.set(xlabel="Added constant ε",ylabel="Signed test numerator")
a.set_title("C   False rejection",loc="left",weight="bold",pad=10)
fig.text(.039,.044,"A and B use the vacuum / pair comparison. C tests a different table with an infinite tail. Only its truncated answer goes negative.",fontsize=10,color=gray)
fig.savefig(ROOT/"factors.png",dpi=180)
