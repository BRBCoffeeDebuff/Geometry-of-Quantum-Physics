"""Timing gains at fixed mean grade, changing the allowed preparation."""
from common import ROOT,read,style,blue,orange,gray,ink,green
import matplotlib.pyplot as plt
import numpy as np
style(plt)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.85))
fig.subplots_adjust(left=.073,right=.974,top=.74,bottom=.17,wspace=.29)
fig.text(.073,.906,"The same mean energy buys different timing precision",weight="bold",size=17)
fig.text(.073,.825,"Score one quantum inside the gate. Divide its probability by the fraction of a period the gate covers.",color=gray)
r=read("energygate-data")[:101]
x=np.array([float(v["grade"]) for v in r])
a.plot(x,[float(v["cap"]) for v in r],color=blue,lw=2.5)
a.axvline(1.368433,c=gray,ls="--",lw=1)
a.text(1.58,.45,"Above 1.37 steps the optimal\norbital has no silent component.",color=gray,fontsize=10)
a.scatter([2],[2.98734714],s=45,c=blue)
a.annotate("2 steps give a ceiling of 2.99",(2,2.98735),xytext=(2.35,2.0),
           arrowprops=dict(arrowstyle="->",color=blue),ha="center",color=blue)
a.set(xlabel="Mean energy steps above the charged ground state",ylabel="Sharp peak ratio with no vacancies",xlim=(0,5),ylim=(0,4.7))
r=read("energygate-direct")
x=1/np.array([float(v["width"]) for v in r])
b.semilogx(x,[float(v["direct_ratio"]) for v in r],"o-",color=orange,lw=2.4,ms=5)
b.axhline(2.98734714,color=blue,lw=2.3)
b.text(45,17,"Both sources average two steps",color=ink,weight="bold")
b.text(82,11.5,"Direct single wave",color=orange)
b.text(45,3.9,"Ceiling without vacancies",color=blue)
b.set(xlabel="Inverse gate fraction  (larger means narrower)",ylabel="Ratio to the gate fraction",ylim=(0,21))
fig.savefig(ROOT/"energygate.png",dpi=180)
